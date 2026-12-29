# ADR-001 — Local sessions and tailored CV version links

- Status: Accepted by Kenny with architecture v0.1 and the M1 plan
- Date: 2026-12-29
- Requirements: AUTH-01, AUTH-02, NFR-03, CTX-04, CV-04, CV-05

## Sessions

Local M1 keeps authentication in memory. Refreshing requires sign-in again. This simplifies local isolation checks at the cost of repeated sign-ins. Before pilot onboarding, choose and verify a secure persistence mechanism. Review shared-device exposure and test refresh, expiry, sign-out, revocation and account switching. The storage mechanism remains undecided.

## Tailored CVs

When tailoring is implemented, associate every tailored CV version with the exact master CV version, candidate context version and job posting version used. Looking up the latest inputs would lose the basis for an earlier draft. Retaining these links requires version records and ownership checks. Verify that updating each input leaves the earlier draft linked to its original three versions. No CV tables are part of M1.
