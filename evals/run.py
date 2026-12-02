"""Run deterministic checks, or optional live Claude checks for human review."""
import argparse
import json
from engine import ROOT, analyze
import claude


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--live', action='store_true', help='Calls Claude with synthetic tickets; API charges may apply.')
    parser.add_argument('--repeat', type=int, default=1)
    args = parser.parse_args()
    if not 1 <= args.repeat <= 10: parser.error('repeat must be 1–10')
    if args.live and not claude.configured(): parser.error('Configure ANTHROPIC_API_KEY and ANTHROPIC_MODEL first.')
    cases = json.loads((ROOT / 'evals/cases.json').read_text())
    passed = total = 0
    for _ in range(args.repeat):
        for case in cases:
            total += 1
            try:
                output = (claude.generate if args.live else analyze)(case['ticket'])
                ok = all(output.get(k) == v for k, v in case['expected'].items()) and output['human_review'] is True
                print(f"{'PASS' if ok else 'FAIL'} {case['id']}: {output['status']}")
                if args.live: print('  HUMAN REVIEW REQUIRED:', output['draft'], '|', output.get('usage', {}))
                passed += int(ok)
            except Exception as exc:
                print(f"FAIL {case['id']}: {type(exc).__name__}")
    print(f'{passed}/{total} structural/reference checks passed. This is not a semantic quality or real-world accuracy score.')
    if args.live: print('Review each generated draft against its evidence before claiming a live AI evaluation pass.')
    return int(passed != total)

if __name__ == '__main__': raise SystemExit(main())
