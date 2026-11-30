# FraudLens: model risk documentation

This is written in the shape of a bank model-risk pack (inventory, intended use, data, performance, limits,
monitoring, controls). FraudLens is an independent portfolio project trained only on synthetic data. It is not a
validated production model, and the numbers below describe performance on synthetic data only.

## 1. Model inventory

| ID | Type | Purpose | Owner artefact |
|---|---|---|---|
| `fraudlens-tabular` | PyTorch MLP (categorical embeddings, 2 hidden layers, LayerNorm, GELU) + Platt calibration | Real-time fraud probability per transaction | `fraudlens/models/tabular.py`, MLflow registry alias `champion` |
| GBDT baseline | LightGBM (scikit-learn HistGradientBoosting where LightGBM cannot load) | Challenger / benchmark | `fraudlens/models/baseline.py` |
| GraphSAGE | PyTorch Geometric, 2 SAGEConv layers | Mule-account / fraud-ring risk per account | `fraudlens/models/gnn.py` |
| `fraudlens-dispute-lora` | Qwen2.5-0.5B-Instruct + LoRA (r=8, q/k/v/o) | Card-dispute reason-code category | `fraudlens/models/dispute_lora.py` |
| Investigator agent | Frontier LLM tool-use loop (provider configurable), or a deterministic planner offline | Assemble cited case files and recommend decisions | `fraudlens/agent/investigator.py` |

## 2. Intended use and limits

* **Use:** decision support for fraud analysts and disputes teams. The system recommends; a named human approves
  or rejects every case (`pending_approval` → `approved` / `rejected`). Nothing is executed automatically. That
  covers blocking cards, filing chargebacks and filing SARs.
* **Out of scope:** automated customer outcomes, credit decisions, any use on real customer data without
  re-development, validation and a data-protection impact assessment.
* **SAR:** the agent can only *recommend* that a Suspicious Activity Report be considered. The decision belongs to
  the nominated officer.

## 3. Data

* Fully synthetic and generated from a fixed seed (`fraudlens/data/generate.py`). The simulator is PaySim-inspired
  (agent-based mobile-money transaction types) with card-not-present payments, device/IP/merchant profiles,
  fraud rings that share devices, and a labelled set of card disputes with Visa/Mastercard reason codes.
* IPs come only from the RFC 5737 documentation ranges. Card numbers are random Luhn-valid numbers on a `400000`
  BIN. Emails use `example.com` and phones use the Ofcom drama range.
* Fraud patterns: account takeover (some with residential-proxy "stealth"), card testing, mule cash-out. Hard
  negatives: legitimate travel, phone upgrades, big-ticket purchases. Label noise: about 3% of fraud labels and
  0.03% of legitimate labels are flipped, to mimic imperfect investigation outcomes.
* **Split:** temporal, 65% train / 15% validation / 20% test by time. All features are point-in-time; a unit
  test (kept in the private test suite) asserts that removing future rows leaves
  every past feature value unchanged.

## 4. Methodology choices

* **Imbalance:** loss weighting with `pos_weight = sqrt(neg/pos)` (the square root dampens the weight), then
  Platt calibration on the validation month to recover honest probabilities. The raw and calibrated models are
  both reported.
* **Operating points:** thresholds are chosen on validation for precision 80% (escalate) and 50% (review). They are
  never tuned on test.
* **Uncertainty:** 95% bootstrap confidence intervals on test PR-AUC. The GNN is reported as mean ± std over 5 seeds.
* **Dispute classifier:** six-way multiple choice. Base and tuned models are scored identically (next-token
  probability of each option letter). All text is PII-redacted and injection-neutralised before training and
  inference. A TF-IDF + logistic-regression baseline is reported alongside.

## 5. Performance

See the README results tables. They are generated from `reports/*.json`, which the training pipelines write and
which MLflow also stores.

## 6. Known limitations

* Synthetic fraud is more separable than real fraud, so absolute numbers are optimistic. The value of the project is
  the method (point-in-time features, temporal split, calibration, gating, governance), not the headline numbers.
* The test month contains around 140 fraud transactions, so the recall-at-precision estimates are coarse; read them
  together with the confidence intervals.
* The 0.5B base model collapses to a single option zero-shot, so "base vs tuned" mostly measures how much
  task adaptation a tiny model needs. The TF-IDF baseline is the stronger reference.
* Gradient × input attributions in `score_transaction` are local and approximate. They are not SHAP values.
* The reason-code mapping is simplified, and Mastercard has consolidated several legacy codes into 4853. Verify it
  against current network rules before any real use.

## 7. Controls

| Risk | Control | Where |
|---|---|---|
| PII sent to an LLM | Regex + Luhn + known-name redaction to placeholders; vault kept server-side; reveal requires analyst + reason and is audited | `governance/pii.py`, `/api/cases/{id}/reveal` |
| Prompt injection via merchant names, memos, narratives | Pattern detection, sentence removal, `<untrusted_data>` envelope with escaping, system-prompt rule, policy override (injection ⇒ never auto-close) | `governance/injection.py`, `governance/guardrails.py` |
| Hallucinated facts | Every claim and narrative sentence must cite an evidence id the agent actually received; failures are sent back to the model (max 2 retries) and then force escalation | `guardrails.check_citations` |
| Overconfident or unsafe decisions | Deterministic policy: no close above the escalation threshold; SAR needs confidence ≥ 0.6; vulnerability ⇒ human handling | `guardrails.policy_check` |
| False promises to customers | Pattern check on all model-written text | `guardrails.check_false_promises` |
| Unaccountable actions | Hash-chained, append-only audit log of every tool call, LLM turn, override, approval and PII reveal; `verify()` detects tampering | `governance/audit.py`, `/api/audit/verify` |
| Silent model regressions | MLflow registry + eval gate: a candidate is promoted to `champion` only if gated metrics do not regress beyond tolerance and floors are met; the decision is logged | `mlops/registry.py` |
| Data drift | PSI per feature against the training reference; >0.25 raises an alert | `mlops/drift.py`, `/api/drift` |
| LLM outage | Visible fallback to the deterministic planner, recorded in the audit log | `Investigator._run_planner` |

## 8. Monitoring plan (if this were productionised)

Weekly: PSI on all model features, score distribution, alert volume, analyst override rate (agent decision vs
human decision), guardrail failure rate and citation-retry rate. Monthly: back-testing against confirmed outcomes
and recalibration if ECE exceeds the gate. Every model change goes through the eval gate and is recorded in the
registry.
