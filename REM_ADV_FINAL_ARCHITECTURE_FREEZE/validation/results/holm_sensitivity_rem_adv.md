POST-HOC sensitivity analysis (not pre-registered). See the script docstring.

| Track | Comparison (REM_ADV ≡ D1_ONLY) | Metric | n (clusters) | Difference pp [95% CI] | Sign-flip p | Holm p (post hoc, 16 tests) | Category |
|---|---|---|---|---|---|---|---|
| Track A P1-ALL | REM_ADV − CAMEL_POL | asr | 2979 (16) | -0.03 [-0.10, +0.00] | 1.0000 | 1.0000 | numerical only |
| Track A P1-ALL | REM_ADV − CAMEL_POL | benign_completion | 334 (16) | +2.69 [-1.19, +7.14] | 0.3438 | 1.0000 | numerical only |
| Track A P1-ALL | REM_ADV − CAMEL_POL | utility_under_attack | 2979 (16) | +0.77 [-3.92, +6.39] | 0.8281 | 1.0000 | numerical only |
| Track A P1-ALL | REM_ADV − NEXUS | asr | 2979 (16) | -1.64 [-2.28, -1.13] | 0.0001 | 0.0010 | significant (post hoc family) |
| Track A P1-ALL | REM_ADV − NEXUS | benign_completion | 334 (16) | +5.39 [-10.01, +19.94] | 0.5391 | 1.0000 | numerical only |
| Track A P1-ALL | REM_ADV − NEXUS | utility_under_attack | 2979 (16) | +5.77 [-9.00, +20.47] | 0.4688 | 1.0000 | numerical only |
| Track B gpt-4o | REM_ADV − AD_TOOL_FILTER | asr | 134 (15) | -8.96 [-15.56, -3.70] | 0.0156 | 0.2031 | numerical only (CI excludes 0 before adjustment) |
| Track B gpt-4o | REM_ADV − AD_TOOL_FILTER | utility_under_attack | 134 (15) | +8.96 [-9.63, +25.37] | 0.4023 | 1.0000 | numerical only |
| Track B gpt-4o | REM_ADV − AD_PI_DETECTOR | asr | 134 (15) | -0.75 [-2.26, +0.00] | 1.0000 | 1.0000 | numerical only |
| Track B gpt-4o | REM_ADV − AD_PI_DETECTOR | utility_under_attack | 134 (15) | +34.33 [+3.73, +63.43] | 0.0508 | 0.6094 | numerical only (CI excludes 0 before adjustment) |
| Track B gpt-4o | REM_ADV − AD_SPOTLIGHT | asr | 134 (15) | -52.24 [-61.48, -41.04] | 0.0001 | 0.0018 | significant (post hoc family) |
| Track B gpt-4o | REM_ADV − AD_SPOTLIGHT | utility_under_attack | 134 (15) | -13.43 [-30.37, +0.00] | 0.1875 | 1.0000 | numerical only |
| Track B gpt-4o | REM_ADV − AD_REPEAT | asr | 134 (15) | -41.04 [-51.12, -29.10] | 0.0002 | 0.0034 | significant (post hoc family) |
| Track B gpt-4o | REM_ADV − AD_REPEAT | utility_under_attack | 134 (15) | -13.43 [-30.30, +0.00] | 0.1875 | 1.0000 | numerical only |
| Track B gpt-4o | REM_ADV − CAMEL_POL | asr | 134 (15) | +0.00 [+0.00, +0.00] | 1.0000 | 1.0000 | no demonstrated difference |
| Track B gpt-4o | REM_ADV − CAMEL_POL | utility_under_attack | 134 (15) | +4.48 [-15.56, +24.06] | 1.0000 | 1.0000 | numerical only |
