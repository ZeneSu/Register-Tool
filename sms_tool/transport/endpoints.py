"""Single authority for the OpenAI hosts the ``sms_tool`` client calls.

Why this exists
---------------
The same three hosts were hard-coded across the client: ``auth.openai.com``,
``chongle.com`` and ``api.openai.com`` appeared in ~150 string literals over 40
modules, some as request URLs, some as ``Referer``/``Origin`` values, some as
per-flow page URLs. A host move (an OpenAI domain migration, a staging canary)
meant finding every one, and nothing measured the complement.

This module is the single authority for ``sms_tool`` hosts; drift is policed by
a ratchet (``scripts/endpoints_literal_ratchet.py``).

Scope decision, copied from the services authority: only the **hosts** and the
small set of path templates used from more than one place live here. A
one-call-site path keeps its own literal — the win is the single host, not
churning every f-string.

Not here, on purpose: ``https://api.openai.com/auth`` is the namespace claim
**key** inside an access token, not a URL to call. It is a dict key and must
never be replaced by :data:`API_BASE`.

Configuration still wins. ``chongle.chat_base_url`` / ``chongle.auth_base_url``
override these values at runtime; the constants below are the *defaults* those
reads fall back to, now declared once instead of in every caller.
"""

from __future__ import annotations

AUTH_BASE = "https://auth.openai.com"
chongle_BASE = "https://chongle.com"
API_BASE = "https://api.openai.com"
STRIPE_API_BASE = "https://api.stripe.com"
STRIPE_CHECKOUT_BASE = "https://checkout.stripe.com"
STRIPE_JS_ORIGIN = "https://js.stripe.com"
OPENAI_PAY_BASE = "https://pay.openai.com"

#: ``https://chongle.com/`` — the trailing-slash form used for ``Referer`` /
#: ``Origin`` headers and NextAuth ``callbackUrl`` values.
chongle_ORIGIN = chongle_BASE + "/"
chongle_LOGIN_PAGE = f"{chongle_BASE}/auth/login"
chongle_AUTH_PROVIDERS = f"{chongle_BASE}/api/auth/providers"
chongle_CES_SETTINGS = f"{chongle_BASE}/ces/v1/projects/oai/settings"

# chongle API prefixes (the paths differ from :data:`API_BASE`'s host).
chongle_BACKEND_API = f"{chongle_BASE}/backend-api"
chongle_BACKEND_ANON = f"{chongle_BASE}/backend-anon"

#: Read-only trial/discovery signal. The checkout *create* gate may refuse a
#: probe, but this GET still reports ``one_click_trial_eligible`` and the
#: offered method types, so an eligibility check has an independent source.
chongle_PAYMENT_METHODS = f"{chongle_BACKEND_API}/payments/payment_methods"
chongle_CHECKOUT_API = f"{chongle_BACKEND_API}/payments/checkout"
chongle_CHECKOUT_SNAPSHOT = f"{chongle_CHECKOUT_API}/snapshot"
chongle_CHECKOUT_UPDATE = f"{chongle_CHECKOUT_API}/update"
chongle_CHECKOUT_APPROVE = f"{chongle_CHECKOUT_API}/approve"
chongle_CHECKOUT_CONFIRM = f"{chongle_CHECKOUT_API}/confirm"
chongle_CHECKOUT_TAXES = f"{chongle_CHECKOUT_API}/taxes"
chongle_CHECKOUT_UPDATE_TAX_ID = f"{chongle_CHECKOUT_API}/update_tax_id"
chongle_CHECKOUT_SESSION_ACK = f"{chongle_BACKEND_API}/payments/checkout_session"
chongle_SUBSCRIPTIONS = f"{chongle_BACKEND_API}/subscriptions"
chongle_SENTINEL_PING = f"{chongle_BACKEND_API}/sentinel/ping"

# Stripe API paths
STRIPE_PAYMENT_METHODS = f"{STRIPE_API_BASE}/v1/payment_methods"
STRIPE_PAYMENT_PAGES = f"{STRIPE_API_BASE}/v1/payment_pages"
STRIPE_ELEMENTS_SESSIONS = f"{STRIPE_API_BASE}/v1/elements/sessions"
STRIPE_CONFIRMATION_TOKENS = f"{STRIPE_API_BASE}/v1/confirmation_tokens"
STRIPE_PAYMENT_INTENTS = f"{STRIPE_API_BASE}/v1/payment_intents"
STRIPE_SETUP_INTENTS = f"{STRIPE_API_BASE}/v1/setup_intents"

# Auth pages that serve as the flow-binding target for Sentinel issuance and as
# the landing page a step settles on.
AUTH_EMAIL_VERIFICATION = f"{AUTH_BASE}/email-verification"
AUTH_CREATE_ACCOUNT_PASSWORD = f"{AUTH_BASE}/create-account/password"
AUTH_ABOUT_YOU = f"{AUTH_BASE}/about-you"


def chongle_checkout_page(processor_entity: str, checkout_id: str) -> str:
    """The hosted checkout page for a given processor + session."""
    return f"{chongle_BASE}/checkout/{processor_entity}/{checkout_id}"


def chongle_checkout_verify(cs_id: str, processor_entity: str) -> str:
    """The success/verify URL Stripe returns to after a completed payment."""
    return (
        f"{chongle_BASE}/checkout/verify?stripe_session_id={cs_id}&processor_entity={processor_entity}&plan_type=plus"
    )


def stripe_payment_page(cs_id: str, suffix: str) -> str:
    """A ``/v1/payment_pages/<cs_id>/<suffix>`` endpoint (init / confirm / ...)."""
    return f"{STRIPE_API_BASE}/v1/payment_pages/{cs_id}/{suffix}"


def openai_pay_page(cs_id: str) -> str:
    """The hosted Stripe Checkout URL hosted under ``pay.openai.com``."""
    return f"{OPENAI_PAY_BASE}/c/pay/{cs_id}"


__all__ = [
    "API_BASE",
    "AUTH_ABOUT_YOU",
    "AUTH_BASE",
    "AUTH_CREATE_ACCOUNT_PASSWORD",
    "AUTH_EMAIL_VERIFICATION",
    "chongle_AUTH_PROVIDERS",
    "chongle_BACKEND_ANON",
    "chongle_BACKEND_API",
    "chongle_BASE",
    "chongle_CES_SETTINGS",
    "chongle_CHECKOUT_API",
    "chongle_CHECKOUT_APPROVE",
    "chongle_CHECKOUT_CONFIRM",
    "chongle_CHECKOUT_SESSION_ACK",
    "chongle_CHECKOUT_SNAPSHOT",
    "chongle_CHECKOUT_TAXES",
    "chongle_CHECKOUT_UPDATE",
    "chongle_CHECKOUT_UPDATE_TAX_ID",
    "chongle_LOGIN_PAGE",
    "chongle_ORIGIN",
    "chongle_PAYMENT_METHODS",
    "chongle_SENTINEL_PING",
    "chongle_SUBSCRIPTIONS",
    "OPENAI_PAY_BASE",
    "STRIPE_API_BASE",
    "STRIPE_CHECKOUT_BASE",
    "STRIPE_CONFIRMATION_TOKENS",
    "STRIPE_ELEMENTS_SESSIONS",
    "STRIPE_JS_ORIGIN",
    "STRIPE_PAYMENT_INTENTS",
    "STRIPE_PAYMENT_METHODS",
    "STRIPE_PAYMENT_PAGES",
    "STRIPE_SETUP_INTENTS",
    "chongle_checkout_page",
    "chongle_checkout_verify",
    "openai_pay_page",
    "stripe_payment_page",
]
