# Job Search Assistant design system

**Approved by Kenny** at the [M1 frontend design checkpoint](M1_PLAN.md#frontend-design-approval-checkpoint). Option 1 establishes the visual identity and form layouts. Option 3 establishes the dashboard styling and information hierarchy. Implementation requires separate authorisation.

## Design for the applicant

The application should feel like a personal career organiser. Give each screen a clear purpose, one prominent action and enough space to scan it. Use familiar language and explain what will happen next. Keep applicants in control of their decisions.

Use a folded bookmark beside the product name. The warm background, dark text and teal actions carry the identity across screens. A small landscape with a path and flag can add warmth to onboarding. Keep it decorative, hide it from screen readers and omit it when space is tight.

## Colour

| Role | Foreground | Background |
| --- | --- | --- |
| Main text | `#172D2A` | Warm paper `#F8F7F2` or white `#FFFFFF` |
| Supporting text | `#526561` | Warm paper or white |
| Primary action | White | Deep teal `#106458`, hover `#0B4D44` |
| Information and keyboard focus | `#24599B` | `#EAF2FF` for information messages |
| Confirmed success | `#176248` | Mint `#DFF2E9` |
| Caution or approaching deadline | `#854B06` | Amber `#FFF2D6` |
| Error | `#A42B34` | `#FDE9E9` |

Pair colour with explicit text. An icon can reinforce the meaning. Reserve strong fills for the primary action and use pale backgrounds sparingly for feedback.

## Typography and layout

Use a system sans-serif font such as Segoe UI. Use bold headings, medium-weight labels and regular body text. Left-align headings, labels and values.

| Element | Desktop | Mobile |
| --- | ---: | ---: |
| Page heading | 32px | 26px |
| Section heading | 22px | 20px |
| Body and input text | 16px | 16px |
| Labels and supporting text | 14px | 14px |

- Use an 8px spacing scale, with 16px page margins on mobile and 32px on desktop. Keep related fields close and leave more room between sections.
- Centre forms in a column up to 400px wide. Keep the simple M1 dashboard within 760px. Let narrow screens stack content in reading order.
- On desktop, place the brand on the left and account controls on the right. On mobile, let the account row wrap below the brand. Keep **Sign out** visible even with a long account identifier.
- Prefer whitespace and thin dividers. Use a white surface with a subtle border for a related group of content. Avoid heavy shadows and nested panels.

## Reusable components

- **Buttons** — Use a filled primary button for sign-in and saving. Use an outline for editing and a quiet text action for cancelling. Aim for 48px-high controls with 8px corners. Let the primary form action fill the available width on narrow screens.
- **Fields** — Keep a visible label above each input. Place any hint or error beside the field it explains. Link that message to the input for screen readers.
- **Feedback** — Put status text near the action and announce changes without requiring users to move focus. Keep the wording specific and avoid exposing technical errors or private details.

## M1 screens and states

The [M1 plan](M1_PLAN.md) limits the first release of the interface to account access and a display name (AUTH-01, AUTH-02, NFR-03, NFR-07).

1. **Sign in.** Show the brand, an invitation reminder, Email, Password and **Sign in**. Explain that refreshing the page signs the user out during local M1. Use a generic sign-in error that does not reveal whether an account exists.
2. **Profile setup.** Ask “What should we call you?” Show one Display name field, “You can change this later” and **Save and continue**. Require 1–80 characters after trimming whitespace.
3. **Dashboard.** Greet the applicant by their saved name. Show one **My profile** section with the display name and **Edit name**. Reuse the field inline with **Save changes** and **Cancel**. Do not show navigation to unavailable features.

| State | Behaviour |
| --- | --- |
| Loading | Show “Checking your profile…” until access and profile checks finish. Keep private content hidden. |
| Empty | Offer setup only when the user is admitted and the service confirms there is no profile. |
| Saving | Show “Saving…” and prevent duplicate submissions. |
| Recoverable error | Preserve edits in the same session. Offer a retry. If a save timed out, check the stored name before retrying. A failed load must never open setup. |
| Success | Announce “Name saved” only after persistence is confirmed. Show the saved value. |
| Access lost | Clear private content and drafts on sign-out, expiry, denial or account change. Ignore late responses from an earlier session. |

Follow the [session decision](decisions/ADR-001-sessions-and-cv-versions.md) before pilot onboarding.

## Dashboard direction for later milestones

Carry forward Option 3’s horizontal navigation, deadline emphasis and compact opportunity rows as those features become available. Give the most urgent action priority, then show opportunities to review and follow-ups. On narrow screens, stack the action below its context. Show queued work separately from completed results.

Explain AI suggestions using evidence and uncertainty. For example, “Your SQL project matches the tools listed. Check whether the employer accepts applicants based in South Africa.” Offer **View role** so the applicant can decide. Avoid unexplained scores, automatic decisions and decorative statistics.

## Accessibility checks for implementation

Target WCAG 2.2 AA. Verify keyboard-only completion, logical focus order, screen-reader announcements, visible labels and linked errors. Use a 3px blue focus outline with a 2px gap. Check text contrast, control boundaries and focus visibility on each surface.

Test at 320px width, desktop sizes and 200% zoom. Confirm that long names and messages wrap without clipping or horizontal scrolling. Verify that switching accounts cannot reveal the previous applicant’s information. These are acceptance checks for the future implementation.
