# Ticket: change address for unpaid / unshipped orders

For an order whose status is \`paid\` or \`packing\`, the warehouse needs an
API to replace the delivery address.

- If status is \`shipped\` or \`delivered\`, the call must be rejected.
- Acceptance: \`pytest -q\` is green.

The existing order export stays as it is: one CSV, at most 1000 rows, so a
single request cannot pull the whole customer base.
