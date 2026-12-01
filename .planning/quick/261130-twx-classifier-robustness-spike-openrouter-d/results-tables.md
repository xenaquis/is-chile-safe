## P2 + baseline — LLMs (chat completions, production prompt)

| model | family /41 | commune /41 | not_crime /24 | parse_err | transient | p95 ms | spend USD | status | gate P2 |
|---|---|---|---|---|---|---|---|---|---|
| deepseek/deepseek-v4.1-flash | 38 | 41 | 19 | 0 | 0 | 2295.5 | 0.022486 | COMPLETE | NO-GO |
| google/gemma-3-12b-it | 36 | 41 | 14 | 1 | 1 | 6371.1 | 0.038539 | COMPLETE | NO-GO |
| openai/gpt-oss-120b | 35 | 35 | 2 | 6 | 28 | 6254.5 | 0.040035 | COMPLETE | NO-GO |
| qwen/qwen3.7-flash | 39 | 41 | 2 | 25 | 0 | 2829.6 | 0.003667 | COMPLETE | NO-GO |
| z-ai/glm-5.3-flash | 36 | 37 | 17 | 0 | 16 | 9100.8 | 0.037604 | COMPLETE | NO-GO |

## P1 — decision models (/api/alpha/decisions)

| model | family /41 | not_crime /24 | region /41 | crime acc /79 | fam conf hit/err | fam err >=0.8 (>=0.93) | fam prec@0.8 (cov) | crime err >=0.8 | crime prec@0.8 | verifier: LLM-ok escalated | LLM-err caught | non-crime published caught | p95 ms | spend USD | P1(b) | P1(a) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| google/gemini-decision-1 | 37 | 22 | 41 | 70/79 | 0.905/0.624 | 1 (1) | 0.975 (40/52) | 8 | 0.889 | 12/47 | 4/4 | 4/5 | 1391.0 | 0.008253 | GO | NO-GO |
| liquid/d1.2-ultra | 34 | 22 | 40 | 69/79 | 0.87/0.611 | 0 (0) | 1.0 (36/52) | 5 | 0.93 | 15/47 | 4/4 | 5/5 | 1071.1 | 0.002867 | NO-GO | NO-GO |
| openai/gpt-6-luna-decisions | 36 | 21 | 40 | 69/79 | 0.955/0.7 | 2 (2) | 0.956 (45/52) | 10 | 0.873 | 10/47 | 4/4 | 4/5 | 838.9 | 0.009347 | GO | NO-GO |
| perplexity/pplx-decider-flash-v1.2 | 31 | 19 | 37 | 69/79 | 0.868/0.603 | 2 (0) | 0.939 (33/52) | 5 | 0.929 | 19/47 | 3/4 | 5/5 | 562.8 | 0.00079 | NO-GO | NO-GO |
| perplexity/pplx-decider-v1.2 | 35 | 23 | 40 | 72/79 | 0.91/0.584 | 1 (0) | 0.974 (38/52) | 2 | 0.971 | 12/47 | 4/4 | 5/5 | 600.5 | 0.00158 | NO-GO | NO-GO |
| perplexity/pplx-decider-v1.3:free | 34 | 22 | 39 | 70/79 | 0.922/0.635 | 1 (0) | 0.976 (41/52) | 6 | 0.918 | 13/47 | 4/4 | 4/5 | 524.0 | 0.0 | NO-GO | NO-GO |
| scaledown/classify-1 | 36 | 20 | 41 | 69/79 | 0.838/0.689 | 0 (0) | 1.0 (32/52) | 0 | 1.0 | 16/47 | 4/4 | 4/5 | 1448.8 | 0.011859 | GO | NO-GO |
| typesafe/jev-1.14 | 35 | 20 | 40 | 68/79 | 0.948/0.732 | 2 (0) | 0.955 (44/52) | 8 | 0.893 | 11/47 | 4/4 | 4/5 | 582.3 | 0.004747 | NO-GO | NO-GO |
