"""Deterministic policy reference implementation; not an AI model."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POLICY = json.loads((ROOT / 'policies/refund-policy-v1.json').read_text(encoding='utf-8'))


def validate(ticket):
    if not isinstance(ticket, dict):
        raise ValueError('Ticket must be an object.')
    allowed = {'message', 'days', 'category', 'condition', 'review_flag'}
    if set(ticket) - allowed:
        raise ValueError('Unexpected ticket fields.')
    message = ticket.get('message', '')
    if not isinstance(message, str) or len(message) > 2000:
        raise ValueError('Message must be text, at most 2000 characters.')
    days = ticket.get('days')
    if days is not None and (type(days) is not int or not 0 <= days <= 36500):
        raise ValueError('Days must be a nonnegative integer or unknown.')
    category = ticket.get('category', 'unknown')
    condition = ticket.get('condition', 'unknown')
    flag = ticket.get('review_flag', 'none')
    if category not in ('standard', 'clearance', 'unknown'):
        raise ValueError('Invalid category.')
    if condition not in ('unopened', 'opened', 'verified_defective', 'unverified_defect', 'unknown'):
        raise ValueError('Invalid condition.')
    if flag not in ('none', 'discrepancy', 'exception', 'fraud_legal_dispute'):
        raise ValueError('Invalid review flag.')
    return {'message': message, 'days': days, 'category': category, 'condition': condition, 'review_flag': flag}


def result(status, ids, reason, draft, missing=None):
    return {'status': status, 'policy_ids': ids, 'evidence': [{'id': i, 'text': POLICY['policies'][i]} for i in ids],
            'reason': reason, 'draft': draft, 'missing': missing or [], 'human_review': True,
            'policy_version': POLICY['version'], 'mode': 'demo'}


def analyze(ticket):
    t = validate(ticket)
    d, c, s = t['days'], t['category'], t['condition']
    if t['review_flag'] != 'none':
        return result('ESCALATE', [], 'Agent flagged a discrepancy, exception, or high-risk issue. Supervisor review required.',
                      'Thank you for reaching out. We need to review your request further before confirming refund eligibility.')
    missing = []
    if d is None: missing.append('delivery date')
    if c == 'unknown': missing.append('product category')
    if s == 'unknown': missing.append('product condition')
    if s == 'unverified_defect': missing.append('defect verification')
    if missing:
        return result('NEEDS_INFORMATION', ['REF-005'], 'Required facts are missing.',
                      'Thank you for contacting us. To review your refund request, we need to confirm: ' + ', '.join(missing) + '. Could you help us with these details?', missing)
    if c == 'clearance' and s == 'verified_defective' and d <= 60:
        return result('ESCALATE', ['REF-003', 'REF-004'], 'Defective-item eligibility conflicts with the clearance final-sale rule. No precedence is defined.',
                      'Thank you for letting us know about the issue. We need to review the applicable refund conditions before confirming eligibility.')
    if c == 'clearance':
        return result('NOT_ELIGIBLE', ['REF-004'], 'Clearance items are final sale under the applicable policy.',
                      'Thank you for reaching out. Based on the details provided, clearance products are final sale and are not eligible for a refund.')
    if s == 'verified_defective':
        if d <= 60:
            return result('ELIGIBLE', ['REF-003'], 'Verified defect within 60 days of delivery.',
                          'Thank you for reporting the issue. Based on the details provided, your product is eligible for a refund under our defective-product policy. We can help you with the next steps.')
        return result('NOT_ELIGIBLE', ['REF-003'], 'Outside the 60-day defective-product refund window.',
                      'Thank you for contacting us. Based on the details provided, your request is outside our 60-day defective-product refund window.')
    if s == 'opened':
        return result('NOT_ELIGIBLE', ['REF-002'], 'Opened, non-defective product.',
                      'Thank you for reaching out. Opened products are not eligible for refunds unless defective. Based on the details provided, your request does not meet this condition.')
    if d <= 30:
        return result('ELIGIBLE', ['REF-001'], 'Unopened standard product within 30 days of delivery.',
                      'Thank you for contacting us. Based on the details provided, your unopened product is eligible for a full refund. We can help you with the next steps.')
    return result('NOT_ELIGIBLE', ['REF-001'], 'Outside the 30-day standard refund window.',
                  'Thank you for reaching out. Based on the details provided, your request is outside our 30-day refund window for unopened standard products.')
