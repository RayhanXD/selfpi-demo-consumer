"""Tiny Stripe-using Python app — SelfPI local demo consumer (gitignored from SelfPI)."""

from __future__ import annotations

import stripe

# True call sites — SelfPI demo bump renames source → payment_method
charge = stripe.Charge.create(payment_method="tok_123")


def charge_customer(customer_card: str) -> object:
    return stripe.Charge.create(payment_method=customer_card)


# False positive trap — in a comment, should not score as a real site
# stripe.Charge.create(source="tok_comment")


def main() -> None:
    print("selfpi-demo-consumer — sample Stripe Charge.create call sites")
    print("Run SelfPI Bump spec → Open PR to rewrite source= → payment_method=")


if __name__ == "__main__":
    main()
