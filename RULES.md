# How to classify a student offer

1. Name the product, region and offer. Split simultaneous offers from the same company. Separate campus seats from personal plans.
2. Open the provider's terms and follow the eligibility section. Check enrollment, residence, age, account type, payment and who verifies eligibility. For campus access use that institution's own IT policy.
3. Record the exact claim date in YYYY-MM-DD format only when the publisher gives one. Keep the end of a trial and the expiry of granted credits in watch_for. Calendar dates do not establish an exact cutoff hour.
4. Record checked_on only after reading the evidence. Preserve the last verified date when access fails. If current eligibility cannot be established, set status to Unknown and retain the prior evidence in the change history.

| status | Evidence needed |
| --- | --- |
| Open | Official instructions currently allow eligible new applicants to claim. |
| Closed | The named window ended or the issuer explicitly closed new applications. Check whether earlier applicants can still finish. |
| Not offered | An explicit exclusion applies to the named benefit. Keep this narrow, such as a standing individual discount. |
| Unknown | Evidence is missing, inaccessible or conflicting. Silence cannot establish an exclusion. |

## CSV conventions

UTF-8 with a header row. Each offer_id keys one benefit in this snapshot. In deadline_kind, published requires claim_by. For unannounced the terms give no date. Use not_applicable for Not offered and unknown when the deadline cannot be verified. All three leave claim_by blank. No blank date means unlimited availability.

The source column links to the policy. In offers.csv the evidence column also points to a supporting passage. If a browser ignores the text fragment, search the source for the product and eligibility section. For campus.csv, match the product and affiliation together. Absence of an exchange-student row means no inference is available.

## Updating

Save the old version. Verify the linked paragraph and any replacement terms, refresh only checked rows, run the validator and review the diff. A past deadline prompts a manual check for an extension. Never award a seat based on a school email alone.

