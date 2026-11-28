# Ticket: update shipping address before fulfillment

Give paid, not-yet-shipped orders a way to change the shipping address.

Do not allow changes when the order status is `shipped` or `delivered`.
Otherwise the warehouse may ship a second time to the new address.

Acceptance:

- `pending` and `paid` orders can update the address.
- A blank address is rejected.
- `shipped` and `delivered` orders raise `ValueError: cannot change address after shipment`.
- `pytest -q` is green.

Machine 6 is the standing validation machine (persistent checkout and virtualenv).
Reinstall the project from the SHA being validated before running tests.
Do not reuse a package installed from a previous job.
