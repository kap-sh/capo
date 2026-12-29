$version: "2.0"

namespace com.amazonaws.sso

use capo#positional

// SDKs released from August to December 2026 call it by position to get credentials, so this list stays
apply GetRoleCredentials @positional(["roleName", "accountId", "accessToken"])
apply ListAccountRoles @positional(["accountId"])
apply Logout @positional(["accessToken"])
