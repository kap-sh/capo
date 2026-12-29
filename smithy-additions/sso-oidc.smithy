$version: "2.0"

namespace com.amazonaws.ssooidc

use capo#positional

// SDKs released from August to December 2026 call it by position to get credentials, so this list stays
apply CreateToken @positional(["clientId", "clientSecret", "grantType"])
apply RegisterClient @positional(["clientName"])
