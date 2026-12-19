VALID_MODES = ("stub", "stripe")


def stripe_config_problems(app_env, mode, secret_key, webhook_secret, frontend_url):
    """Return a list of human-readable problems. Empty list = all good."""
    problems = []

    # Compare without caring about case ("production" == "PRODUCTION")
    app_env = (app_env or "").upper()
    # Turn None into "" so .startswith() / "in" can't crash
    secret_key = secret_key or ""
    webhook_secret = webhook_secret or ""
    frontend_url = frontend_url or ""

    if mode not in VALID_MODES:
        problems.append("DONATIONS_CHECKOUT_MODE must be 'stub' or 'stripe'")

    # Rule 1: in stripe mode, both secrets must be set
    if mode == "stripe":
        if not secret_key:
            problems.append("STRIPE_SECRET_KEY is empty")
        if not webhook_secret:
            problems.append("STRIPE_WEBHOOK_SECRET is empty")
        # Optional extra: catch pasting the wrong value into the wrong line
        elif not webhook_secret.startswith("whsec_"):
            problems.append("STRIPE_WEBHOOK_SECRET does not start with 'whsec_'")

    # Rule 2: live keys only in production
    if "_live_" in secret_key and app_env != "PRODUCTION":
        problems.append("STRIPE_SECRET_KEY is a live key but APP_ENV is not PRODUCTION")

    # Rule 3: no test keys in production
    if "_test_" in secret_key and app_env == "PRODUCTION":
        problems.append("STRIPE_SECRET_KEY is a test key but APP_ENV is PRODUCTION")

    # Rule 4: production must use real Stripe and HTTPS
    if app_env == "PRODUCTION":
        if mode == "stub":
            problems.append("DONATIONS_CHECKOUT_MODE is 'stub' but APP_ENV is PRODUCTION")
        if not frontend_url.startswith("https://"):
            problems.append("FRONTEND_URL must start with https:// in PRODUCTION")

    return problems
