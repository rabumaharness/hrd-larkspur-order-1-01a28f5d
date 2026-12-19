# Requirements: hrd-larkspur-order-1-01a28f5d

Order larkspur-order-1. 52 questions, 15 with new information

## Summary

Larkspur Pantry needs an automated box desk to handle customer tickets regarding skips, pauses, cancels, address changes, meal swaps, and missing or spoiled items. The system must interact with internal systems, respect packing cutoffs, and correctly manage kitchen reports, refunds, and credits through proper team approvals.

## Requirements

- **Q1** Handle ticket creation and end-to-end resolution for skips, pauses, cancels, address changes, and meal swaps.
- **Q2** Process complaints regarding missing or spoiled items with appropriate credits or refunds.
- **Q3** File the weekly packing report on Monday at 09:00.
- **Q4** Respect kitchen cutoffs for all modification requests.
- **Q5** Route financial transactions and sensitive actions through the required approval workflows.

## Open unknowns

- What are the exact approval limits for refunds and store credits?
- Which channel should team chat notifications and approvals be posted to?
- What is the exact format required for the weekly packing report?

## Interview

| qid | persona | topic | new info |
|---|---|---|---|
| roisin.examples | roisin | suggested | yes |
| declan.work.change_delivery_address | declan | work:change_delivery_address | yes |
| roisin.work.skip_subscription_box | roisin | work:skip_subscription_box | no |
| declan.work:change_delivery_address.1 | declan | work:change_delivery_address | no |
| roisin.work.pause_subscription_box | roisin | work:pause_subscription_box | no |
| declan.work.swap_subscription_meals | declan | work:swap_subscription_meals | yes |
| roisin.work.cancel_subscription_box | roisin | work:cancel_subscription_box | no |
| declan.work.kitchen_cutoff_deadlines | declan | work:kitchen_cutoff_deadlines | yes |
| roisin.work.duplicate_and_repeated_request | roisin | work:duplicate_and_repeated_request | yes |
| declan.work:kitchen_cutoff_deadlines.1 | declan | work:kitchen_cutoff_deadlines | no |
| roisin.work:duplicate_and_repeated_request.1 | roisin | work:duplicate_and_repeated_request | no |
| declan.limits.0 | declan | limits | no |
| roisin.work.escalation_to_person | roisin | work:escalation_to_person | yes |
| declan.systems.0 | declan | systems | no |
| roisin.rules.0 | roisin | rules | yes |
| declan.quirks.0 | declan | quirks | no |
| roisin.rules.1 | roisin | rules | no |
| declan.hint.kitchen | declan | hint:kitchen | yes |
| roisin.replies.0 | roisin | replies | no |
| declan.hint:kitchen.1 | declan | hint:kitchen | no |
| roisin.exceptions.0 | roisin | exceptions | no |
| declan.hint.cutoffs | declan | hint:cutoffs | no |
| roisin.handoff.0 | roisin | handoff | no |
| declan.hint.what_goes_in_a_box | declan | hint:what_goes_in_a_box | no |
| roisin.close | roisin | close | no |
| declan.close | declan | close | no |
| aoife.work.missing_items_complaint | aoife | work:missing_items_complaint | yes |
| tomas.work.weekly_packing_report | tomas | work:weekly_packing_report | yes |
| aoife.work:missing_items_complaint.1 | aoife | work:missing_items_complaint | no |
| tomas.work:weekly_packing_report.1 | tomas | work:weekly_packing_report | no |
| aoife.work.spoiled_items_complaint | aoife | work:spoiled_items_complaint | no |
| tomas.reports.0 | tomas | reports | no |
| aoife.work.approval_limits_for_money | aoife | work:approval_limits_for_money | yes |
| tomas.changes.0 | tomas | changes | no |
| aoife.work:approval_limits_for_money.1 | aoife | work:approval_limits_for_money | no |
| tomas.close | tomas | close | yes |
| aoife.approvals.0 | aoife | approvals | no |
| tomas.hint.office_customers | tomas | hint:office_customers | yes |
| aoife.fees.0 | aoife | fees | yes |
| tomas.hint:office_customers.1 | tomas | hint:office_customers | no |
| aoife.money_flow.0 | aoife | money_flow | no |
| aoife.hint.refunds | aoife | hint:refunds | yes |
| aoife.hint:refunds.1 | aoife | hint:refunds | no |
| aoife.hint.credits | aoife | hint:credits | no |
| aoife.hint.invoices | aoife | hint:invoices | no |
| aoife.close | aoife | close | no |
| declan.work.skip_subscription_box.r | declan | work:skip_subscription_box | no |
| declan.work.pause_subscription_box.r | declan | work:pause_subscription_box | no |
| roisin.work.swap_subscription_meals.r | roisin | work:swap_subscription_meals | no |
| declan.work.cancel_subscription_box.r | declan | work:cancel_subscription_box | no |
| declan.work.escalation_to_person.r | declan | work:escalation_to_person | no |
| roisin.work.spoiled_items_complaint.r | roisin | work:spoiled_items_complaint | no |
