import re
from typing import Dict, Any


def analyze_document_content(text: str) -> Dict[str, Any]:
    """Extracts document classification, executive summary, key clauses, and risk tier."""
    lower = text.lower()
    word_count = len(text.split())

    if 'confidential' in lower or 'non-disclosure' in lower:
        doc_type = 'Non-Disclosure Agreement (NDA)'
    elif 'statement of work' in lower or 'services' in lower:
        doc_type = 'Master Services Agreement (MSA)'
    elif 'employment' in lower or 'salary' in lower:
        doc_type = 'Employment Contract'
    elif 'lease' in lower or 'tenant' in lower:
        doc_type = 'Commercial Lease'
    else:
        doc_type = 'Commercial Contract'

    clauses = []
    if 'confidential' in lower:
        clauses.append({'title': 'Confidentiality', 'severity': 'Standard', 'excerpt': 'Non-disclosure obligations identified.'})
    if 'termination' in lower:
        clauses.append({'title': 'Termination Notice', 'severity': 'Moderate', 'excerpt': 'Termination notice window specified.'})
    if 'liability' in lower:
        clauses.append({'title': 'Limitation of Liability', 'severity': 'Protective', 'excerpt': 'Liability cap detected in agreement.'})
    if 'indemnif' in lower:
        clauses.append({'title': 'Indemnification', 'severity': 'Elevated', 'excerpt': 'Mutual or unilateral indemnity terms present.'})

    risk_tier = 'LOW'
    if 'liability' not in lower:
        risk_tier = 'HIGH'
    elif 'indemnif' in lower:
        risk_tier = 'MEDIUM'

    sentences = [s.strip() for s in re.split(r'(?<=[.!?])\s+', text.strip()) if s.strip()]
    summary = ' '.join(sentences[:2]) if sentences else text[:200]
    summary = f"[{doc_type} • {word_count} words] {summary}"

    return {
        'document_type': doc_type,
        'risk_tier': risk_tier,
        'summary_text': summary,
        'key_clauses': clauses,
    }
