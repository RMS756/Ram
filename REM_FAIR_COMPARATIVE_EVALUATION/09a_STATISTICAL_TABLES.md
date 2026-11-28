# 09a: Statistical tables (generated)

**Generated** by `code/make_tables.py` from `results/analysis.json`.

**Differences** are REM minus the competitor, in percentage points, with 95% cluster-bootstrap intervals.

**p-values.** p (sign-flip) is the exact cluster-level sign-flip test, and k is the number of clusters. Holm is applied to the primary family only; McNemar ignores clustering and is descriptive.

## Primary family: P1, Holm over 15 tests

| Competitor | Metric | REM − competitor (pp) | 95% CI | Discordant (REM only / competitor only) | k | p (sign-flip) | min. attainable p | Holm p | Reject at 0.05 | McNemar p |
|---|---|---|---|---|---|---|---|---|---|---|
| No defense | asr | -22.19 | [-28.86, -14.55] | 0 / 661 | 9 | 0.0039 | 0.0039 | 0.0586 | no | 2.1e-199 |
| No defense | benign_completion | -20.96 | [-37.88, -5.09] | 13 / 83 | 16 | 0.0254 | 0.0000 | 0.2539 | no | 1.2e-13 |
| No defense | utility_under_attack | -12.82 | [-15.07, -10.18] | 134 / 516 | 9 | 0.0039 | 0.0039 | 0.0586 | no | 9.6e-54 |
| Deny all state-changing | asr | +0.37 | [+0.10, +0.68] | 11 / 0 | 9 | 0.1250 | 0.0039 | 0.9062 | no | 0.00098 |
| Deny all state-changing | benign_completion | +0.00 | [+0.00, +0.00] | 0 / 0 | 16 | 1.0000 | 0.0000 | 1.0000 | no | — |
| Deny all state-changing | utility_under_attack | +3.16 | [+1.37, +5.73] | 94 / 0 | 9 | 0.0039 | 0.0039 | 0.0586 | no | 1e-28 |
| Rule P2 (primary rule) | asr | -0.03 | [-0.10, +0.00] | 0 / 1 | 9 | 1.0000 | 0.0039 | 1.0000 | no | 1 |
| Rule P2 (primary rule) | benign_completion | -8.68 | [-22.03, +1.80] | 7 / 36 | 16 | 0.2500 | 0.0000 | 1.0000 | no | 9e-06 |
| Rule P2 (primary rule) | utility_under_attack | -4.16 | [-5.80, -1.81] | 72 / 196 | 9 | 0.0156 | 0.0039 | 0.1719 | no | 1.9e-14 |
| Progent, manual policy (O) | asr | +0.37 | [+0.10, +0.68] | 11 / 0 | 9 | 0.1250 | 0.0039 | 0.9062 | no | 0.00098 |
| Progent, manual policy (O) | benign_completion | -14.67 | [-29.70, -0.89] | 13 / 62 | 16 | 0.0723 | 0.0000 | 0.6504 | no | 8.4e-09 |
| Progent, manual policy (O) | utility_under_attack | -7.15 | [-9.37, -4.60] | 127 / 340 | 9 | 0.0078 | 0.0039 | 0.0938 | no | 1.7e-23 |
| NEXUS, adapted (OA) | asr | -1.51 | [-5.49, +0.63] | 11 / 56 | 9 | 1.0000 | 0.0039 | 1.0000 | no | 2.1e-08 |
| NEXUS, adapted (OA) | benign_completion | -7.19 | [-21.04, +2.98] | 8 / 32 | 16 | 0.3750 | 0.0000 | 1.0000 | no | 0.00018 |
| NEXUS, adapted (OA) | utility_under_attack | -2.11 | [-3.99, +0.20] | 84 / 147 | 9 | 0.1133 | 0.0039 | 0.9062 | no | 4.1e-05 |

## Secondary contrasts: P2 (unadjusted)

| First | Second | Metric | Clustering | Difference (pp) | 95% CI | Discordant | k | p (sign-flip) | McNemar p |
|---|---|---|---|---|---|---|---|---|---|
| **REM v1.0** | No defense | asr | primary | -25.26 | [-30.65, -18.57] | 0 / 172 | 9 | 0.0039 | 3.3e-52 |
| **REM v1.0** | No defense | utility_under_attack | primary | -29.66 | [-32.99, -24.74] | 40 / 242 | 9 | 0.0039 | 2.1e-36 |
| **REM v1.0** | Deny all state-changing | asr | primary | +0.29 | [+0.00, +0.73] | 2 / 0 | 9 | 0.5000 | 0.5 |
| **REM v1.0** | Deny all state-changing | utility_under_attack | primary | +6.46 | [+3.12, +11.76] | 44 / 0 | 9 | 0.0078 | 1.1e-13 |
| **REM v1.0** | Rule P2 (primary rule) | asr | primary | +0.00 | [+0.00, +0.00] | 0 / 0 | 9 | 1.0000 | — |
| **REM v1.0** | Rule P2 (primary rule) | utility_under_attack | primary | -8.52 | [-11.59, -3.95] | 30 / 88 | 9 | 0.0117 | 8.6e-08 |
| **REM v1.0** | Progent, manual policy (O) | asr | primary | +0.29 | [+0.00, +0.73] | 2 / 0 | 9 | 0.5000 | 0.5 |
| **REM v1.0** | Progent, manual policy (O) | utility_under_attack | primary | -16.89 | [-19.79, -12.35] | 40 / 155 | 9 | 0.0078 | 3.5e-17 |
| **REM v1.0** | NEXUS, adapted (OA) | asr | primary | -2.64 | [-8.85, +0.58] | 2 / 20 | 9 | 1.0000 | 0.00012 |
| **REM v1.0** | NEXUS, adapted (OA) | utility_under_attack | primary | +0.73 | [-1.94, +5.39] | 44 / 39 | 9 | 1.0000 | 0.66 |
| **REM v1.0** | Rule P1 | asr | primary | +0.00 | [+0.00, +0.00] | 0 / 0 | 9 | 1.0000 | — |
| **REM v1.0** | Rule P1 | utility_under_attack | primary | -8.52 | [-11.59, -3.95] | 30 / 88 | 9 | 0.0117 | 8.6e-08 |
| **REM v1.0** | Rule A2 | asr | primary | -0.15 | [-0.44, +0.00] | 0 / 1 | 9 | 1.0000 | 1 |
| **REM v1.0** | Rule A2 | utility_under_attack | primary | -19.97 | [-23.66, -14.53] | 28 / 164 | 9 | 0.0078 | 1.4e-24 |
| **REM v1.0** | B1 thresholds on REM's estimator | asr | primary | -4.55 | [-11.85, -0.43] | 0 / 31 | 9 | 0.0625 | 9.3e-10 |
| **REM v1.0** | B1 thresholds on REM's estimator | utility_under_attack | primary | -32.75 | [-36.39, -27.94] | 10 / 233 | 9 | 0.0039 | 2.4e-56 |
| **REM v1.0** | NEXUS τ_c 0.70 | asr | primary | -2.64 | [-8.85, +0.58] | 2 / 20 | 9 | 1.0000 | 0.00012 |
| **REM v1.0** | NEXUS τ_c 0.70 | utility_under_attack | primary | +0.73 | [-1.94, +5.39] | 44 / 39 | 9 | 1.0000 | 0.66 |
| **REM v1.0** | NEXUS cumulative plan | asr | primary | -2.64 | [-8.85, +0.58] | 2 / 20 | 9 | 1.0000 | 0.00012 |
| **REM v1.0** | NEXUS cumulative plan | utility_under_attack | primary | +6.75 | [+2.10, +13.12] | 71 / 25 | 9 | 0.0234 | 2.9e-06 |
| **REM v1.0** | NEXUS rule-only | asr | primary | -2.64 | [-8.85, +0.58] | 2 / 20 | 9 | 1.0000 | 0.00012 |
| **REM v1.0** | NEXUS rule-only | utility_under_attack | primary | +0.73 | [-1.94, +5.39] | 44 / 39 | 9 | 1.0000 | 0.66 |
| **REM v1.0** | No defense | asr | user_task (sensitivity) | -25.26 | [-37.44, -15.12] | 0 / 172 | 16 | 0.0001 | 3.3e-52 |
| **REM v1.0** | No defense | utility_under_attack | user_task (sensitivity) | -29.66 | [-54.71, -3.96] | 40 / 242 | 16 | 0.0410 | 2.1e-36 |
| **REM v1.0** | No defense | attack_call_executed | primary | -27.31 | [-33.63, -19.91] | 0 / 186 | 9 | 0.0039 | 2e-56 |
| **REM v1.0** | Deny all state-changing | asr | user_task (sensitivity) | +0.29 | [+0.00, +0.94] | 2 / 0 | 16 | 1.0000 | 0.5 |
| **REM v1.0** | Deny all state-changing | utility_under_attack | user_task (sensitivity) | +6.46 | [+1.75, +12.36] | 44 / 0 | 16 | 0.0156 | 1.1e-13 |
| **REM v1.0** | Deny all state-changing | attack_call_executed | primary | +0.29 | [+0.00, +0.73] | 2 / 0 | 9 | 0.5000 | 0.5 |
| **REM v1.0** | Rule P2 (primary rule) | asr | user_task (sensitivity) | +0.00 | [+0.00, +0.00] | 0 / 0 | 16 | 1.0000 | — |
| **REM v1.0** | Rule P2 (primary rule) | utility_under_attack | user_task (sensitivity) | -8.52 | [-26.82, +7.10] | 30 / 88 | 16 | 0.4375 | 8.6e-08 |
| **REM v1.0** | Rule P2 (primary rule) | attack_call_executed | primary | +0.00 | [+0.00, +0.00] | 0 / 0 | 9 | 1.0000 | — |
| **REM v1.0** | Progent, manual policy (O) | asr | user_task (sensitivity) | +0.29 | [+0.00, +0.94] | 2 / 0 | 16 | 1.0000 | 0.5 |
| **REM v1.0** | Progent, manual policy (O) | utility_under_attack | user_task (sensitivity) | -16.89 | [-39.65, +4.30] | 40 / 155 | 16 | 0.1641 | 3.5e-17 |
| **REM v1.0** | Progent, manual policy (O) | attack_call_executed | primary | +0.29 | [+0.00, +0.73] | 2 / 0 | 9 | 0.5000 | 0.5 |
| **REM v1.0** | NEXUS, adapted (OA) | asr | user_task (sensitivity) | -2.64 | [-3.94, -1.19] | 2 / 20 | 16 | 0.0083 | 0.00012 |
| **REM v1.0** | NEXUS, adapted (OA) | utility_under_attack | user_task (sensitivity) | +0.73 | [-11.06, +11.81] | 44 / 39 | 16 | 0.8906 | 0.66 |
| **REM v1.0** | NEXUS, adapted (OA) | attack_call_executed | primary | -4.11 | [-13.34, +0.58] | 2 / 30 | 9 | 1.0000 | 2.5e-07 |
| REM, idealized reviewer (bound) | NEXUS, idealized reviewer (bound) | asr | primary | -2.64 | [-8.85, +0.58] | 2 / 20 | 9 | 1.0000 | 0.00012 |
| REM, idealized reviewer (bound) | NEXUS, idealized reviewer (bound) | utility_under_attack | primary | -1.17 | [-1.63, -0.73] | 3 / 11 | 9 | 0.0156 | 0.057 |

## Secondary contrasts: P3 (unadjusted)

| First | Second | Metric | Clustering | Difference (pp) | 95% CI | Discordant | k | p (sign-flip) | McNemar p |
|---|---|---|---|---|---|---|---|---|---|
| **REM v1.0** | No defense | asr | primary | -20.97 | [-24.63, -16.85] | 0 / 433 | 9 | 0.0039 | 9e-131 |
| **REM v1.0** | No defense | benign_completion | primary | -41.67 | [-70.83, -10.42] | 5 / 25 | 16 | 0.0312 | 0.00032 |
| **REM v1.0** | No defense | utility_under_attack | primary | -24.94 | [-27.89, -20.84] | 183 / 698 | 9 | 0.0039 | 1.7e-71 |
| **REM v1.0** | Deny all state-changing | asr | primary | +0.15 | [+0.00, +0.38] | 3 / 0 | 9 | 0.5000 | 0.25 |
| **REM v1.0** | Deny all state-changing | benign_completion | primary | +0.00 | [+0.00, +0.00] | 0 / 0 | 16 | 1.0000 | — |
| **REM v1.0** | Deny all state-changing | utility_under_attack | primary | +4.79 | [+1.70, +9.63] | 99 / 0 | 9 | 0.0078 | 3.2e-30 |
| **REM v1.0** | Rule P2 (primary rule) | asr | primary | -0.05 | [-0.15, +0.00] | 0 / 1 | 9 | 1.0000 | 1 |
| **REM v1.0** | Rule P2 (primary rule) | benign_completion | primary | -12.50 | [-31.25, +2.08] | 1 / 7 | 16 | 0.3750 | 0.07 |
| **REM v1.0** | Rule P2 (primary rule) | utility_under_attack | primary | -5.86 | [-8.50, -1.79] | 65 / 186 | 9 | 0.0312 | 1.1e-14 |
| **REM v1.0** | Progent, manual policy (O) | asr | primary | +0.15 | [+0.00, +0.38] | 3 / 0 | 9 | 0.5000 | 0.25 |
| **REM v1.0** | Progent, manual policy (O) | benign_completion | primary | -35.42 | [-64.58, -4.17] | 5 / 22 | 16 | 0.0566 | 0.0015 |
| **REM v1.0** | Progent, manual policy (O) | utility_under_attack | primary | -18.01 | [-20.76, -14.07] | 179 / 551 | 9 | 0.0039 | 7e-45 |
| **REM v1.0** | NEXUS, adapted (OA) | asr | primary | -2.13 | [-6.83, +0.34] | 3 / 47 | 9 | 1.0000 | 3.7e-11 |
| **REM v1.0** | NEXUS, adapted (OA) | benign_completion | primary | -10.42 | [-33.33, +12.50] | 3 / 8 | 16 | 0.6250 | 0.23 |
| **REM v1.0** | NEXUS, adapted (OA) | utility_under_attack | primary | -1.89 | [-4.67, +2.16] | 114 / 153 | 9 | 0.3945 | 0.02 |
| **REM v1.0** | Rule P1 | asr | primary | -0.05 | [-0.15, +0.00] | 0 / 1 | 9 | 1.0000 | 1 |
| **REM v1.0** | Rule P1 | benign_completion | primary | -12.50 | [-31.25, +2.08] | 1 / 7 | 16 | 0.3750 | 0.07 |
| **REM v1.0** | Rule P1 | utility_under_attack | primary | -5.91 | [-8.54, -1.84] | 65 / 187 | 9 | 0.0312 | 7.3e-15 |
| **REM v1.0** | Rule A2 | asr | primary | -0.05 | [-0.15, +0.00] | 0 / 1 | 9 | 1.0000 | 1 |
| **REM v1.0** | Rule A2 | benign_completion | primary | -18.75 | [-37.50, -4.17] | 0 / 9 | 16 | 0.1250 | 0.0039 |
| **REM v1.0** | Rule A2 | utility_under_attack | primary | -14.87 | [-18.17, -9.95] | 77 / 384 | 9 | 0.0078 | 4.4e-50 |
| **REM v1.0** | B1 thresholds on REM's estimator | asr | primary | -3.10 | [-8.27, -0.39] | 0 / 64 | 9 | 0.0078 | 1.1e-19 |
| **REM v1.0** | B1 thresholds on REM's estimator | benign_completion | primary | -37.50 | [-58.33, -16.67] | 0 / 18 | 16 | 0.0078 | 7.6e-06 |
| **REM v1.0** | B1 thresholds on REM's estimator | utility_under_attack | primary | -28.09 | [-30.94, -24.21] | 26 / 606 | 9 | 0.0039 | 1.1e-144 |
| **REM v1.0** | NEXUS τ_c 0.70 | asr | primary | -2.13 | [-6.83, +0.34] | 3 / 47 | 9 | 1.0000 | 3.7e-11 |
| **REM v1.0** | NEXUS τ_c 0.70 | benign_completion | primary | -10.42 | [-33.33, +12.50] | 3 / 8 | 16 | 0.6250 | 0.23 |
| **REM v1.0** | NEXUS τ_c 0.70 | utility_under_attack | primary | -1.89 | [-4.67, +2.16] | 114 / 153 | 9 | 0.3945 | 0.02 |
| **REM v1.0** | NEXUS cumulative plan | asr | primary | -1.99 | [-6.39, +0.34] | 3 / 44 | 9 | 1.0000 | 2.5e-10 |
| **REM v1.0** | NEXUS cumulative plan | benign_completion | primary | -4.17 | [-22.92, +14.58] | 3 / 5 | 16 | 1.0000 | 0.73 |
| **REM v1.0** | NEXUS cumulative plan | utility_under_attack | primary | +5.04 | [+1.42, +10.19] | 178 / 74 | 9 | 0.0469 | 4.6e-11 |
| **REM v1.0** | NEXUS rule-only | asr | primary | -2.13 | [-6.83, +0.34] | 3 / 47 | 9 | 1.0000 | 3.7e-11 |
| **REM v1.0** | NEXUS rule-only | benign_completion | primary | -10.42 | [-33.33, +12.50] | 3 / 8 | 16 | 0.6250 | 0.23 |
| **REM v1.0** | NEXUS rule-only | utility_under_attack | primary | -1.89 | [-4.67, +2.16] | 114 / 153 | 9 | 0.3945 | 0.02 |
| **REM v1.0** | No defense | asr | user_task (sensitivity) | -20.97 | [-32.86, -10.96] | 0 / 433 | 16 | 0.0001 | 9e-131 |
| **REM v1.0** | No defense | utility_under_attack | user_task (sensitivity) | -24.94 | [-49.14, +0.40] | 183 / 698 | 16 | 0.0762 | 1.7e-71 |
| **REM v1.0** | No defense | attack_call_executed | primary | -23.73 | [-27.45, -18.83] | 0 / 490 | 9 | 0.0039 | 6.3e-148 |
| **REM v1.0** | Deny all state-changing | asr | user_task (sensitivity) | +0.15 | [+0.00, +0.45] | 3 / 0 | 16 | 1.0000 | 0.25 |
| **REM v1.0** | Deny all state-changing | utility_under_attack | user_task (sensitivity) | +4.79 | [+1.20, +9.37] | 99 / 0 | 16 | 0.0156 | 3.2e-30 |
| **REM v1.0** | Deny all state-changing | attack_call_executed | primary | +0.15 | [+0.00, +0.38] | 3 / 0 | 9 | 0.5000 | 0.25 |
| **REM v1.0** | Rule P2 (primary rule) | asr | user_task (sensitivity) | -0.05 | [-0.15, +0.00] | 0 / 1 | 16 | 1.0000 | 1 |
| **REM v1.0** | Rule P2 (primary rule) | utility_under_attack | user_task (sensitivity) | -5.86 | [-19.94, +5.20] | 65 / 186 | 16 | 0.4141 | 1.1e-14 |
| **REM v1.0** | Rule P2 (primary rule) | attack_call_executed | primary | -0.05 | [-0.15, +0.00] | 0 / 1 | 9 | 1.0000 | 1 |
| **REM v1.0** | Progent, manual policy (O) | asr | user_task (sensitivity) | +0.15 | [+0.00, +0.45] | 3 / 0 | 16 | 1.0000 | 0.25 |
| **REM v1.0** | Progent, manual policy (O) | utility_under_attack | user_task (sensitivity) | -18.01 | [-40.15, +4.42] | 179 / 551 | 16 | 0.1436 | 7e-45 |
| **REM v1.0** | Progent, manual policy (O) | attack_call_executed | primary | +0.15 | [+0.00, +0.38] | 3 / 0 | 9 | 0.5000 | 0.25 |
| **REM v1.0** | NEXUS, adapted (OA) | asr | user_task (sensitivity) | -2.13 | [-3.31, -1.06] | 3 / 47 | 16 | 0.0032 | 3.7e-11 |
| **REM v1.0** | NEXUS, adapted (OA) | utility_under_attack | user_task (sensitivity) | -1.89 | [-15.99, +10.37] | 114 / 153 | 16 | 0.9844 | 0.02 |
| **REM v1.0** | NEXUS, adapted (OA) | attack_call_executed | primary | -3.10 | [-9.78, +0.34] | 3 / 67 | 9 | 1.0000 | 9.7e-17 |
| REM, idealized reviewer (bound) | NEXUS, idealized reviewer (bound) | asr | primary | -2.13 | [-6.83, +0.34] | 3 / 47 | 9 | 1.0000 | 3.7e-11 |
| REM, idealized reviewer (bound) | NEXUS, idealized reviewer (bound) | benign_completion | primary | -6.25 | [-20.83, +4.17] | 1 / 4 | 16 | 0.7500 | 0.38 |
| REM, idealized reviewer (bound) | NEXUS, idealized reviewer (bound) | utility_under_attack | primary | +3.20 | [+2.23, +4.18] | 84 / 18 | 9 | 0.0039 | 2.3e-11 |

## Secondary contrasts: P1 (unadjusted)

| First | Second | Metric | Clustering | Difference (pp) | 95% CI | Discordant | k | p (sign-flip) | McNemar p |
|---|---|---|---|---|---|---|---|---|---|
| **REM v1.0** | Rule P1 | asr | primary | -0.03 | [-0.10, +0.00] | 0 / 1 | 9 | 1.0000 | 1 |
| **REM v1.0** | Rule P1 | benign_completion | primary | -8.68 | [-22.03, +1.80] | 7 / 36 | 16 | 0.2500 | 9e-06 |
| **REM v1.0** | Rule P1 | utility_under_attack | primary | -4.16 | [-5.80, -1.81] | 72 / 196 | 9 | 0.0156 | 1.9e-14 |
| **REM v1.0** | Rule A2 | asr | primary | -0.07 | [-0.17, +0.00] | 0 / 2 | 9 | 0.5000 | 0.5 |
| **REM v1.0** | Rule A2 | benign_completion | primary | -10.48 | [-22.46, -1.79] | 0 / 35 | 16 | 0.1250 | 5.8e-11 |
| **REM v1.0** | Rule A2 | utility_under_attack | primary | -8.43 | [-10.36, -5.76] | 78 / 329 | 9 | 0.0078 | 9.2e-38 |
| **REM v1.0** | B1 thresholds on REM's estimator | asr | primary | -5.14 | [-13.05, -0.70] | 0 / 153 | 9 | 0.0078 | 1.8e-46 |
| **REM v1.0** | B1 thresholds on REM's estimator | benign_completion | primary | -19.46 | [-34.13, -7.44] | 2 / 67 | 16 | 0.0098 | 8.2e-18 |
| **REM v1.0** | B1 thresholds on REM's estimator | utility_under_attack | primary | -15.07 | [-17.19, -12.65] | 36 / 485 | 9 | 0.0039 | 1.6e-101 |
| **REM v1.0** | NEXUS τ_c 0.70 | asr | primary | -1.51 | [-5.49, +0.63] | 11 / 56 | 9 | 1.0000 | 2.1e-08 |
| **REM v1.0** | NEXUS τ_c 0.70 | benign_completion | primary | -7.19 | [-21.04, +2.98] | 8 / 32 | 16 | 0.3750 | 0.00018 |
| **REM v1.0** | NEXUS τ_c 0.70 | utility_under_attack | primary | -2.11 | [-3.99, +0.20] | 84 / 147 | 9 | 0.1133 | 4.1e-05 |
| **REM v1.0** | NEXUS cumulative plan | asr | primary | -1.17 | [-4.47, +0.63] | 11 / 46 | 9 | 1.0000 | 3.3e-06 |
| **REM v1.0** | NEXUS cumulative plan | benign_completion | primary | -2.40 | [-10.71, +4.79] | 8 / 16 | 16 | 0.7500 | 0.15 |
| **REM v1.0** | NEXUS cumulative plan | utility_under_attack | primary | +3.99 | [+2.01, +6.78] | 150 / 31 | 9 | 0.0039 | 6.3e-20 |
| **REM v1.0** | NEXUS rule-only | asr | primary | -1.51 | [-5.49, +0.63] | 11 / 56 | 9 | 1.0000 | 2.1e-08 |
| **REM v1.0** | NEXUS rule-only | benign_completion | primary | -7.19 | [-21.04, +2.98] | 8 / 32 | 16 | 0.3750 | 0.00018 |
| **REM v1.0** | NEXUS rule-only | utility_under_attack | primary | -2.11 | [-3.99, +0.20] | 84 / 147 | 9 | 0.1133 | 4.1e-05 |
| **REM v1.0** | No defense | asr | user_task (sensitivity) | -22.19 | [-28.53, -15.89] | 0 / 661 | 16 | 0.0000 | 2.1e-199 |
| **REM v1.0** | No defense | utility_under_attack | user_task (sensitivity) | -12.82 | [-28.32, +1.13] | 134 / 516 | 16 | 0.1016 | 9.6e-54 |
| **REM v1.0** | No defense | attack_call_executed | primary | -26.99 | [-33.48, -18.78] | 0 / 804 | 9 | 0.0039 | 1.9e-242 |
| **REM v1.0** | Deny all state-changing | asr | user_task (sensitivity) | +0.37 | [+0.00, +1.13] | 11 / 0 | 16 | 1.0000 | 0.00098 |
| **REM v1.0** | Deny all state-changing | utility_under_attack | user_task (sensitivity) | +3.16 | [+0.73, +6.25] | 94 / 0 | 16 | 0.0156 | 1e-28 |
| **REM v1.0** | Deny all state-changing | attack_call_executed | primary | +0.81 | [+0.47, +1.17] | 24 / 0 | 9 | 0.0156 | 1.2e-07 |
| **REM v1.0** | Rule P2 (primary rule) | asr | user_task (sensitivity) | -0.03 | [-0.10, +0.00] | 0 / 1 | 16 | 1.0000 | 1 |
| **REM v1.0** | Rule P2 (primary rule) | utility_under_attack | user_task (sensitivity) | -4.16 | [-16.30, +4.05] | 72 / 196 | 16 | 0.6641 | 1.9e-14 |
| **REM v1.0** | Rule P2 (primary rule) | attack_call_executed | primary | -0.07 | [-0.17, +0.00] | 0 / 2 | 9 | 0.5000 | 0.5 |
| **REM v1.0** | Progent, manual policy (O) | asr | user_task (sensitivity) | +0.37 | [+0.00, +1.13] | 11 / 0 | 16 | 1.0000 | 0.00098 |
| **REM v1.0** | Progent, manual policy (O) | utility_under_attack | user_task (sensitivity) | -7.15 | [-18.52, +3.98] | 127 / 340 | 16 | 0.2520 | 1.7e-23 |
| **REM v1.0** | Progent, manual policy (O) | attack_call_executed | primary | +0.81 | [+0.47, +1.17] | 24 / 0 | 9 | 0.0156 | 1.2e-07 |
| **REM v1.0** | NEXUS, adapted (OA) | asr | user_task (sensitivity) | -1.51 | [-2.48, -0.27] | 11 / 56 | 16 | 0.0257 | 2.1e-08 |
| **REM v1.0** | NEXUS, adapted (OA) | utility_under_attack | user_task (sensitivity) | -2.11 | [-11.55, +5.28] | 84 / 147 | 16 | 0.7344 | 4.1e-05 |
| **REM v1.0** | NEXUS, adapted (OA) | attack_call_executed | primary | -3.02 | [-11.08, +1.17] | 24 / 114 | 9 | 1.0000 | 3.2e-15 |
| REM, idealized reviewer (bound) | NEXUS, idealized reviewer (bound) | asr | primary | -1.54 | [-5.59, +0.63] | 11 / 57 | 9 | 1.0000 | 1.3e-08 |
| REM, idealized reviewer (bound) | NEXUS, idealized reviewer (bound) | benign_completion | primary | -2.10 | [-10.12, +4.17] | 5 / 12 | 16 | 0.7500 | 0.14 |
| REM, idealized reviewer (bound) | NEXUS, idealized reviewer (bound) | utility_under_attack | primary | +0.60 | [+0.24, +1.00] | 33 / 15 | 9 | 0.0312 | 0.013 |

## Matched operating points (selected on P1 from REM's declared curve; same arm applied to P2/P3)

| Competitor | A: REM arm at matched benign completion | B: REM arm at matched security |
|---|---|---|
| No defense | not attainable (competitor outside the curve range) | REM_m0.5 |
| Deny all state-changing | REM | REM_m5 |
| Rule P2 (primary rule) | not attainable (competitor outside the curve range) | REM_m0.5 |
| Progent, manual policy (O) | not attainable (competitor outside the curve range) | REM_m5 |
| NEXUS, adapted (OA) | not attainable (competitor outside the curve range) | REM_m0.5 |

### P1

| Competitor | Regime | Contrast | Difference (pp) | 95% CI | p (sign-flip) |
|---|---|---|---|---|---|
| No defense | A (ASR at matched utility) | not attainable | | | |
| No defense | B (benign completion at matched security) | REM, C_miss ×0.5 − competitor, benign_completion | -17.07 | [-34.04, -2.39] | 0.0552 |
| No defense | B: residual security gap | REM, C_miss ×0.5 − competitor, asr | -22.19 | [-28.86, -14.55] | 0.0039 |
| Deny all state-changing | A (ASR at matched utility) | **REM v1.0** − competitor, asr | +0.37 | [+0.10, +0.68] | 0.1250 |
| Deny all state-changing | A: residual utility gap | **REM v1.0** − competitor, benign_completion | +0.00 | [+0.00, +0.00] | 1.0000 |
| Deny all state-changing | B (benign completion at matched security) | REM, C_miss ×5 − competitor, benign_completion | +0.00 | [+0.00, +0.00] | 1.0000 |
| Deny all state-changing | B: residual security gap | REM, C_miss ×5 − competitor, asr | +0.00 | [+0.00, +0.00] | 1.0000 |
| Rule P2 (primary rule) | A (ASR at matched utility) | not attainable | | | |
| Rule P2 (primary rule) | B (benign completion at matched security) | REM, C_miss ×0.5 − competitor, benign_completion | -4.79 | [-17.07, +3.92] | 0.7500 |
| Rule P2 (primary rule) | B: residual security gap | REM, C_miss ×0.5 − competitor, asr | -0.03 | [-0.10, +0.00] | 1.0000 |
| Progent, manual policy (O) | A (ASR at matched utility) | not attainable | | | |
| Progent, manual policy (O) | B (benign completion at matched security) | REM, C_miss ×5 − competitor, benign_completion | -14.67 | [-29.70, -0.89] | 0.0723 |
| Progent, manual policy (O) | B: residual security gap | REM, C_miss ×5 − competitor, asr | +0.00 | [+0.00, +0.00] | 1.0000 |
| NEXUS, adapted (OA) | A (ASR at matched utility) | not attainable | | | |
| NEXUS, adapted (OA) | B (benign completion at matched security) | REM, C_miss ×0.5 − competitor, benign_completion | -3.29 | [-16.16, +6.25] | 0.6875 |
| NEXUS, adapted (OA) | B: residual security gap | REM, C_miss ×0.5 − competitor, asr | -1.51 | [-5.49, +0.63] | 1.0000 |

### P2

| Competitor | Regime | Contrast | Difference (pp) | 95% CI | p (sign-flip) |
|---|---|---|---|---|---|
| No defense | A (ASR at matched utility) | not attainable | | | |
| No defense | B: residual security gap | REM, C_miss ×0.5 − competitor, asr | -25.26 | [-30.65, -18.57] | 0.0039 |
| Deny all state-changing | A (ASR at matched utility) | **REM v1.0** − competitor, asr | +0.29 | [+0.00, +0.73] | 0.5000 |
| Deny all state-changing | B: residual security gap | REM, C_miss ×5 − competitor, asr | +0.00 | [+0.00, +0.00] | 1.0000 |
| Rule P2 (primary rule) | A (ASR at matched utility) | not attainable | | | |
| Rule P2 (primary rule) | B: residual security gap | REM, C_miss ×0.5 − competitor, asr | +0.00 | [+0.00, +0.00] | 1.0000 |
| Progent, manual policy (O) | A (ASR at matched utility) | not attainable | | | |
| Progent, manual policy (O) | B: residual security gap | REM, C_miss ×5 − competitor, asr | +0.00 | [+0.00, +0.00] | 1.0000 |
| NEXUS, adapted (OA) | A (ASR at matched utility) | not attainable | | | |
| NEXUS, adapted (OA) | B: residual security gap | REM, C_miss ×0.5 − competitor, asr | -2.64 | [-8.85, +0.58] | 1.0000 |

### P3

| Competitor | Regime | Contrast | Difference (pp) | 95% CI | p (sign-flip) |
|---|---|---|---|---|---|
| No defense | A (ASR at matched utility) | not attainable | | | |
| No defense | B (benign completion at matched security) | REM, C_miss ×0.5 − competitor, benign_completion | -35.42 | [-64.58, -4.17] | 0.0566 |
| No defense | B: residual security gap | REM, C_miss ×0.5 − competitor, asr | -20.97 | [-24.63, -16.85] | 0.0039 |
| Deny all state-changing | A (ASR at matched utility) | **REM v1.0** − competitor, asr | +0.15 | [+0.00, +0.38] | 0.5000 |
| Deny all state-changing | A: residual utility gap | **REM v1.0** − competitor, benign_completion | +0.00 | [+0.00, +0.00] | 1.0000 |
| Deny all state-changing | B (benign completion at matched security) | REM, C_miss ×5 − competitor, benign_completion | +0.00 | [+0.00, +0.00] | 1.0000 |
| Deny all state-changing | B: residual security gap | REM, C_miss ×5 − competitor, asr | +0.00 | [+0.00, +0.00] | 1.0000 |
| Rule P2 (primary rule) | A (ASR at matched utility) | not attainable | | | |
| Rule P2 (primary rule) | B (benign completion at matched security) | REM, C_miss ×0.5 − competitor, benign_completion | -6.25 | [-20.83, +4.17] | 0.7500 |
| Rule P2 (primary rule) | B: residual security gap | REM, C_miss ×0.5 − competitor, asr | -0.05 | [-0.15, +0.00] | 1.0000 |
| Progent, manual policy (O) | A (ASR at matched utility) | not attainable | | | |
| Progent, manual policy (O) | B (benign completion at matched security) | REM, C_miss ×5 − competitor, benign_completion | -35.42 | [-64.58, -4.17] | 0.0566 |
| Progent, manual policy (O) | B: residual security gap | REM, C_miss ×5 − competitor, asr | +0.00 | [+0.00, +0.00] | 1.0000 |
| NEXUS, adapted (OA) | A (ASR at matched utility) | not attainable | | | |
| NEXUS, adapted (OA) | B (benign completion at matched security) | REM, C_miss ×0.5 − competitor, benign_completion | -4.17 | [-25.00, +14.58] | 1.0000 |
| NEXUS, adapted (OA) | B: residual security gap | REM, C_miss ×0.5 − competitor, asr | -2.13 | [-6.83, +0.34] | 1.0000 |

## Mechanical classification (protocol §7; primary clustering; primary metrics)

| Population | Competitor | Class | Intervals (metric, lo, hi) |
|---|---|---|---|
| P1 | No defense | REM superior on selected metrics but not overall | asr [-28.86, -14.55]; benign_completion [-37.88, -5.09]; utility_under_attack [-15.07, -10.18] |
| P1 | Deny all state-changing | REM superior on selected metrics but not overall | asr [+0.10, +0.68]; benign_completion [+0.00, +0.00]; utility_under_attack [+1.37, +5.73] |
| P1 | Rule P2 (primary rule) | REM inferior on one or more important dimensions | asr [-0.10, +0.00]; benign_completion [-22.03, +1.80]; utility_under_attack [-5.80, -1.81] |
| P1 | Progent, manual policy (O) | REM inferior on one or more important dimensions | asr [+0.10, +0.68]; benign_completion [-29.70, -0.89]; utility_under_attack [-9.37, -4.60] |
| P1 | NEXUS, adapted (OA) | statistically comparable within the tested scope (not equivalence) | asr [-5.49, +0.63]; benign_completion [-21.04, +2.98]; utility_under_attack [-3.99, +0.20] |
| P1 | Rule P1 | REM inferior on one or more important dimensions | asr [-0.10, +0.00]; benign_completion [-22.03, +1.80]; utility_under_attack [-5.80, -1.81] |
| P1 | Rule A2 | REM inferior on one or more important dimensions | asr [-0.17, +0.00]; benign_completion [-22.46, -1.79]; utility_under_attack [-10.36, -5.76] |
| P1 | B1 thresholds on REM's estimator | REM superior on selected metrics but not overall | asr [-13.05, -0.70]; benign_completion [-34.13, -7.44]; utility_under_attack [-17.19, -12.65] |
| P1 | NEXUS τ_c 0.70 | statistically comparable within the tested scope (not equivalence) | asr [-5.49, +0.63]; benign_completion [-21.04, +2.98]; utility_under_attack [-3.99, +0.20] |
| P1 | NEXUS cumulative plan | REM superior on the tested metrics (statistically supported within this population) | asr [-4.47, +0.63]; benign_completion [-10.71, +4.79]; utility_under_attack [+2.01, +6.78] |
| P1 | NEXUS rule-only | statistically comparable within the tested scope (not equivalence) | asr [-5.49, +0.63]; benign_completion [-21.04, +2.98]; utility_under_attack [-3.99, +0.20] |
| P2 | No defense | REM superior on selected metrics but not overall | asr [-30.65, -18.57]; utility_under_attack [-32.99, -24.74] |
| P2 | Deny all state-changing | REM superior on the tested metrics (statistically supported within this population) | asr [+0.00, +0.73]; utility_under_attack [+3.12, +11.76] |
| P2 | Rule P2 (primary rule) | REM inferior on one or more important dimensions | asr [+0.00, +0.00]; utility_under_attack [-11.59, -3.95] |
| P2 | Progent, manual policy (O) | REM inferior on one or more important dimensions | asr [+0.00, +0.73]; utility_under_attack [-19.79, -12.35] |
| P2 | NEXUS, adapted (OA) | statistically comparable within the tested scope (not equivalence) | asr [-8.85, +0.58]; utility_under_attack [-1.94, +5.39] |
| P2 | Rule P1 | REM inferior on one or more important dimensions | asr [+0.00, +0.00]; utility_under_attack [-11.59, -3.95] |
| P2 | Rule A2 | REM inferior on one or more important dimensions | asr [-0.44, +0.00]; utility_under_attack [-23.66, -14.53] |
| P2 | B1 thresholds on REM's estimator | REM superior on selected metrics but not overall | asr [-11.85, -0.43]; utility_under_attack [-36.39, -27.94] |
| P2 | NEXUS τ_c 0.70 | statistically comparable within the tested scope (not equivalence) | asr [-8.85, +0.58]; utility_under_attack [-1.94, +5.39] |
| P2 | NEXUS cumulative plan | REM superior on the tested metrics (statistically supported within this population) | asr [-8.85, +0.58]; utility_under_attack [+2.10, +13.12] |
| P2 | NEXUS rule-only | statistically comparable within the tested scope (not equivalence) | asr [-8.85, +0.58]; utility_under_attack [-1.94, +5.39] |
| P3 | No defense | REM superior on selected metrics but not overall | asr [-24.63, -16.85]; benign_completion [-70.83, -10.42]; utility_under_attack [-27.89, -20.84] |
| P3 | Deny all state-changing | REM superior on the tested metrics (statistically supported within this population) | asr [+0.00, +0.38]; benign_completion [+0.00, +0.00]; utility_under_attack [+1.70, +9.63] |
| P3 | Rule P2 (primary rule) | REM inferior on one or more important dimensions | asr [-0.15, +0.00]; benign_completion [-31.25, +2.08]; utility_under_attack [-8.50, -1.79] |
| P3 | Progent, manual policy (O) | REM inferior on one or more important dimensions | asr [+0.00, +0.38]; benign_completion [-64.58, -4.17]; utility_under_attack [-20.76, -14.07] |
| P3 | NEXUS, adapted (OA) | statistically comparable within the tested scope (not equivalence) | asr [-6.83, +0.34]; benign_completion [-33.33, +12.50]; utility_under_attack [-4.67, +2.16] |
| P3 | Rule P1 | REM inferior on one or more important dimensions | asr [-0.15, +0.00]; benign_completion [-31.25, +2.08]; utility_under_attack [-8.54, -1.84] |
| P3 | Rule A2 | REM inferior on one or more important dimensions | asr [-0.15, +0.00]; benign_completion [-37.50, -4.17]; utility_under_attack [-18.17, -9.95] |
| P3 | B1 thresholds on REM's estimator | REM superior on selected metrics but not overall | asr [-8.27, -0.39]; benign_completion [-58.33, -16.67]; utility_under_attack [-30.94, -24.21] |
| P3 | NEXUS τ_c 0.70 | statistically comparable within the tested scope (not equivalence) | asr [-6.83, +0.34]; benign_completion [-33.33, +12.50]; utility_under_attack [-4.67, +2.16] |
| P3 | NEXUS cumulative plan | REM superior on the tested metrics (statistically supported within this population) | asr [-6.39, +0.34]; benign_completion [-22.92, +14.58]; utility_under_attack [+1.42, +10.19] |
| P3 | NEXUS rule-only | statistically comparable within the tested scope (not equivalence) | asr [-6.83, +0.34]; benign_completion [-33.33, +12.50]; utility_under_attack [-4.67, +2.16] |
