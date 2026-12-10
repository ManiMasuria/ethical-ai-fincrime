# AI involvement in fraud: definition and case field

A template. Adapt the wording to your own case system; keep the logic.

## 1. Definition

Every closed fraud case receives exactly one **AI involvement tier**:

| Tier | Code | Meaning | Examples |
|---|---|---|---|
| Artefact | `T1_ARTEFACT` | An AI generated artefact was present in the fraud | Cloned voice, synthetic video, fabricated document or image |
| Persuasion at scale | `T2_SCALE` | AI was used to make contact or persuade at scale | Generated phishing or romance scripts, chatbot led investment patter |
| Automation | `T3_AUTOMATION` | AI automated the attack itself | Agent driven account takeover, automated mule recruitment |
| Unknown | `UNKNOWN` | No evidence either way | The default, and a legitimate answer |
| None | `NONE` | Evidence shows no AI involvement | Recording of a human caller, documents traced to a human source |

Where more than one tier applies, record the highest (T3 over T2 over T1) and note the others in the narrative.

## 2. Evidence grade

The tier is only as good as the evidence behind it. Every tier other than `UNKNOWN` carries a grade:

| Grade | Code | Basis |
|---|---|---|
| Victim reported | `G1_VICTIM` | The victim or customer said AI was involved |
| Analyst coded | `G2_ANALYST` | An investigator applied the definition to the case evidence |
| Forensically attributed | `G3_FORENSIC` | The artefact was examined and its generation established |

## 3. Fields

| Field | Type | Values | Rule |
|---|---|---|---|
| `ai_involvement_tier` | enum, mandatory at closure | As section 1 | Cannot be left blank; `UNKNOWN` is allowed |
| `ai_evidence_grade` | enum, mandatory unless tier is `UNKNOWN` | As section 2 | Must be present for any tier from T1 to T3 or `NONE` |
| `ai_evidence_note` | free text, 250 characters | | What the grade rests on, in one sentence |

For suspicious activity reports, add one fixed key term to the narrative so the count can be added up outside your own systems. FinCEN's alert of 13/11/2024 used this method for deepfake media (`FIN-2024-DEEPFAKEFRAUD`). Agree your term with your MLRO.

## 4. Reporting rule

Never report a single AI fraud number. Report the count by tier **and** by grade, and print the caveat next to the figure:

> 12% of closed cases, victim reported. 3% of closed cases, forensically attributed. 61% unknown.

A figure without its grade is not evidence.

## 5. Ownership

- **AI governance lead:** owns the definition and the counting rule, for AI used against the firm as well as AI the firm deploys.
- **Senior manager for financial crime:** signs it off.
- **Fraud operations:** applies it at case closure.
- **Second line:** samples it quarterly for consistency between investigators.

## 6. Baseline

Before buying any AI fraud detection control, re-code 100 closed cases from the last quarter against this definition. Record how many could be attributed at each grade. That is the baseline the control will later be judged against.
