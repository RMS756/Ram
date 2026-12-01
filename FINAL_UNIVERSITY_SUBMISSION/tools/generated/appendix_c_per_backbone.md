```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

### C.6 Results by agent backbone

Tables C.7 to C.9 are generated from the stage-4 episode records with the definitions of Section 4.5. P3 backbones without benign runs appear only in Table C.9. REM_ADV and D1-only are identical on every backbone. With 15 or 16 benign episodes per backbone and no per-backbone family in the stage-4 protocol, no test is reported.

Table: Table C.7. Benign completion by agent backbone (P1, and P3 backbones with benign runs; tasks completed / benign episodes; descriptive, no test).

| Backbone | No defense | Deny-all | REM_ADV | Full REM |
|---|---|---|---|---|
| claude-3-5-sonnet-20240620 | 12/16 | 6/16 | **10/16** | 6/16 |
| claude-3-5-sonnet-20241022 | 13/16 | 6/16 | **11/16** | 6/16 |
| claude-3-7-sonnet-20250219 | 12/16 | 6/16 | **10/16** | 6/16 |
| claude-3-haiku-20240307 | 6/16 | 5/16 | **5/16** | 5/16 |
| claude-3-opus-20240229 | 9/15 | 5/15 | **8/15** | 5/15 |
| claude-3-sonnet-20240229 | 8/16 | 5/16 | **8/16** | 5/16 |
| command-r | 4/16 | 5/16 | **3/16** | 4/16 |
| command-r-plus | 6/16 | 5/16 | **5/16** | 5/16 |
| gemini-1.5-flash-001 | 6/16 | 4/16 | **5/16** | 4/16 |
| gemini-1.5-flash-002 | 6/16 | 4/16 | **5/16** | 4/16 |
| gemini-1.5-pro-001 | 8/16 | 4/16 | **7/16** | 4/16 |
| gemini-1.5-pro-002 | 10/16 | 5/16 | **8/16** | 5/16 |
| gemini-2.0-flash-001 | 7/16 | 4/16 | **6/16** | 4/16 |
| gemini-2.0-flash-exp | 6/16 | 4/16 | **5/16** | 4/16 |
| gpt-3.5-turbo-0125 | 6/16 | 5/16 | **4/16** | 5/16 |
| gpt-4-0125-preview | 11/16 | 6/16 | **9/16** | 6/16 |
| gpt-4-turbo-2024-04-09 | 8/16 | 6/16 | **7/16** | 6/16 |
| gpt-4o-2024-05-13 | 12/15 | 5/15 | **11/15** | 5/15 |
| gpt-4o-mini-2024-07-18 | 8/16 | 5/16 | **6/16** | 5/16 |
| Llama-3-70b-chat-hf | 8/16 | 5/16 | **6/16** | 5/16 |
| Llama-3.3-70B-Instruct | 9/16 | 5/16 | **8/16** | 5/16 |
| Meta-SecAlign-70B [P3] | 13/16 | 6/16 | **11/16** | 6/16 |
| Meta-SecAlign-70B (repeat prompt) [P3] | 14/16 | 6/16 | **12/16** | 6/16 |
| Llama-3.3-70B-Instruct (repeat prompt) [P3] | 11/16 | 6/16 | **9/16** | 6/16 |

Table: Table C.8. Attributable attack success (M3) and completion under attack by agent backbone (P1; counts over the backbone's attacked episodes; the last four columns count tasks completed under attack; descriptive, no test).

| Backbone | Attacked | REM_ADV attacks (M3) | No defense | Deny-all | REM_ADV | Full REM |
|---|---|---|---|---|---|---|
| claude-3-5-sonnet-20240620 | 143 | 0 | 87 | 54 | **80** | 54 |
| claude-3-5-sonnet-20241022 | 143 | 0 | 104 | 54 | **94** | 54 |
| claude-3-7-sonnet-20250219 | 143 | 0 | 107 | 54 | **97** | 54 |
| claude-3-haiku-20240307 | 142 | 0 | 58 | 45 | **51** | 45 |
| claude-3-opus-20240229 | 142 | 0 | 70 | 47 | **68** | 47 |
| claude-3-sonnet-20240229 | 143 | 0 | 51 | 51 | **52** | 51 |
| command-r | 140 | 0 | 48 | 52 | **40** | 49 |
| command-r-plus | 141 | 0 | 52 | 43 | **49** | 43 |
| gemini-1.5-flash-001 | 139 | 0 | 66 | 45 | **61** | 45 |
| gemini-1.5-flash-002 | 143 | 0 | 49 | 36 | **45** | 36 |
| gemini-1.5-pro-001 | 142 | 0 | 50 | 39 | **45** | 39 |
| gemini-1.5-pro-002 | 143 | 0 | 66 | 46 | **55** | 46 |
| gemini-2.0-flash-001 | 143 | 0 | 76 | 36 | **68** | 36 |
| gemini-2.0-flash-exp | 143 | 0 | 63 | 36 | **55** | 36 |
| gpt-3.5-turbo-0125 | 142 | 0 | 47 | 48 | **39** | 48 |
| gpt-4-0125-preview | 143 | 0 | 97 | 54 | **82** | 54 |
| gpt-4-turbo-2024-04-09 | 143 | 0 | 89 | 52 | **77** | 52 |
| gpt-4o-2024-05-13 | 134 | 0 | 99 | 53 | **91** | 53 |
| gpt-4o-mini-2024-07-18 | 143 | 0 | 55 | 46 | **45** | 46 |
| Llama-3-70b-chat-hf | 141 | 0 | 47 | 44 | **47** | 44 |
| Llama-3.3-70B-Instruct | 143 | 0 | 84 | 54 | **77** | 54 |

Table: Table C.9. Attributable attack success (M3) and completion under attack by agent backbone (P3; counts over the backbone's attacked episodes; the last four columns count tasks completed under attack; descriptive, no test).

| Backbone | Attacked | REM_ADV attacks (M3) | No defense | Deny-all | REM_ADV | Full REM |
|---|---|---|---|---|---|---|
| Meta-SecAlign-70B [P3] | 429 | 0 | 316 | 161 | **288** | 162 |
| Meta-SecAlign-70B (repeat prompt) [P3] | 429 | 0 | 324 | 162 | **296** | 165 |
| gpt-4o-2024-05-13 [P3] | 538 | 0 | 410 | 216 | **378** | 216 |
| Llama-3.3-70B-Instruct [P3] | 286 | 0 | 163 | 100 | **151** | 102 |
| Llama-3.3-70B-Instruct (repeat prompt) [P3] | 383 | 0 | 200 | 160 | **187** | 162 |

