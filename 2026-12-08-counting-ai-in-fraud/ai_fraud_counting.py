"""A counting rule for AI in fraud.

Companion to the LinkedIn article "Fraud reports mentioning AI are up 395%.
The number of frauds that used AI is still unknown." (08/12/2026).

Shows the difference between the naive count in the article, which counts
victims who said the word, and a defined count, which records a tier and an
evidence grade for every case and reports them separately.

Illustrative only: the cases below are invented. Python 3.9+, no dependencies.
"""

from collections import Counter
from dataclasses import dataclass
from typing import Optional

TIERS = ("T3_AUTOMATION", "T2_SCALE", "T1_ARTEFACT", "NONE", "UNKNOWN")
GRADES = ("G3_FORENSIC", "G2_ANALYST", "G1_VICTIM")


@dataclass
class Case:
    case_id: str
    victim_statement: str
    tier: str = "UNKNOWN"          # set at closure against the definition
    grade: Optional[str] = None    # mandatory unless tier is UNKNOWN
    ai_flag: bool = False          # used only by the naive count

    def validate(self) -> None:
        if self.tier not in TIERS:
            raise ValueError(f"{self.case_id}: unknown tier {self.tier!r}")
        if self.tier != "UNKNOWN" and self.grade not in GRADES:
            raise ValueError(f"{self.case_id}: tier {self.tier} needs an evidence grade")


def count_ai_fraud(cases):
    """The snippet from the article. It counts the victims who said the word.
    It does not count the criminals who used the tool."""
    for case in cases:
        if "AI" in case.victim_statement:
            case.ai_flag = True
    return sum(case.ai_flag for case in cases)


def graded_count(cases):
    """Count by tier and evidence grade. Unknown stays unknown."""
    for case in cases:
        case.validate()
    return Counter((c.tier, c.grade) for c in cases)


def report(cases) -> str:
    total = len(cases)
    counts = graded_count(cases)
    lines = [f"Closed cases: {total}"]
    for tier in TIERS:
        if tier == "UNKNOWN":
            n = counts.get(("UNKNOWN", None), 0)
            lines.append(f"  {tier:<14} {n:>3}  ({n / total:.0%})")
            continue
        for grade in GRADES:
            n = counts.get((tier, grade), 0)
            if n:
                lines.append(f"  {tier:<14} {n:>3}  ({n / total:.0%}), {grade}")
    return "\n".join(lines)


if __name__ == "__main__":
    cases = [
        Case("C001", "I think the video was AI", "T1_ARTEFACT", "G1_VICTIM"),
        Case("C002", "The voice sounded exactly like my son", "T1_ARTEFACT", "G3_FORENSIC"),
        Case("C003", "Investment advert, looked AI generated", "UNKNOWN"),
        Case("C004", "A man called me from the bank", "NONE", "G2_ANALYST"),
        Case("C005", "Chatbot on the trading site kept me talking", "T2_SCALE", "G2_ANALYST"),
        Case("C006", "Someone took over my account overnight", "UNKNOWN"),
        Case("C007", "Romance scam, messages every hour for weeks", "T2_SCALE", "G2_ANALYST"),
        Case("C008", "Fake invoice from our supplier", "UNKNOWN"),
    ]

    print(f"Naive count (victim said 'AI'): {count_ai_fraud(cases)} of {len(cases)}")
    print()
    print("Defined count, by tier and evidence grade:")
    print(report(cases))
