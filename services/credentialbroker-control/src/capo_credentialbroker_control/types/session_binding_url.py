"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#SessionBindingUrl``."""

from typing import TypeAlias

"""A return URL on your own domain that the end user's browser is sent to once they finish granting consent. Register the URLs a provider accepts when you create or update it; a request that starts a consent session must then name one of them. Must use https, except for a loopback host (localhost, 127.0.0.0/8, or [::1]), where http is also accepted. A port is optional and is matched exactly, so a client listening on a loopback port must register that port."""
SessionBindingUrl: TypeAlias = str
