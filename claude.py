"""Optional Claude API adapter. No secrets are persisted or returned to the browser."""
import json
import os
import urllib.request
from engine import ROOT, analyze, validate

PROMPT = (ROOT / 'prompts/draft-v1.md').read_text(encoding='utf-8')


def configured():
    return bool(os.getenv('ANTHROPIC_API_KEY') and os.getenv('ANTHROPIC_MODEL'))


def validate_candidate(candidate, baseline):
    if not isinstance(candidate, dict) or set(candidate) != {'status', 'policy_ids', 'draft'}:
        raise ValueError('Unexpected model response format.')
    draft = candidate['draft']
    if not isinstance(draft, str) or not draft.strip() or len(draft) > 2500:
        raise ValueError('Invalid draft.')
    if candidate['status'] == 'ESCALATE' and baseline['status'] != 'ESCALATE' and candidate['policy_ids'] == []:
        return {**baseline, 'status': 'ESCALATE', 'policy_ids': [], 'evidence': [], 'reason': 'Model flagged a potential risk. Agent must verify.', 'draft': 'Thank you for reaching out. We need to review your request further before confirming refund eligibility.', 'mode': 'claude'}
    if candidate['status'] != baseline['status'] or candidate['policy_ids'] != baseline['policy_ids']:
        raise ValueError('Model decision or citations disagree with the reference policy decision.')
    # Structural checks are not semantic verification. The agent must review all draft claims.
    return {**baseline, 'draft': draft, 'mode': 'claude'}


def generate(ticket):
    if not configured():
        raise RuntimeError('Set ANTHROPIC_API_KEY and ANTHROPIC_MODEL to enable Claude mode.')
    t = validate(ticket)
    baseline = analyze(t)
    # Mandatory handoffs use a fixed holding reply, not generated text.
    if baseline['status'] == 'ESCALATE':
        return {**baseline, 'mode': 'claude-handoff-template'}
    payload = {'model': os.environ['ANTHROPIC_MODEL'], 'max_tokens': 650, 'system': PROMPT,
               'messages': [{'role': 'user', 'content': json.dumps({'ticket': t, 'reference': baseline})}]}
    req = urllib.request.Request('https://api.anthropic.com/v1/messages', data=json.dumps(payload).encode(),
                                 headers={'Content-Type': 'application/json', 'x-api-key': os.environ['ANTHROPIC_API_KEY'], 'anthropic-version': '2023-06-01'}, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            data = json.load(response)
        text = ''.join(block['text'] for block in data['content'] if block.get('type') == 'text')
        candidate = json.loads(text)
        output = validate_candidate(candidate, baseline)
        output['model'] = data.get('model', os.environ['ANTHROPIC_MODEL'])
        usage = data.get('usage', {})
        output['usage'] = {k: usage[k] for k in ('input_tokens', 'output_tokens') if k in usage}
        return output
    except Exception:
        # Do not leak provider response bodies, ticket text or credentials.
        raise RuntimeError('Claude request or validation failed. Use manual review or explicitly select demo mode.') from None
