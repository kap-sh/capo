$version: "2.0"

namespace com.amazonaws.sts

use capo#positional

// SDKs released from August to December 2026 call it by position to get credentials, so this list stays
apply AssumeRole @positional(["RoleArn", "RoleSessionName"])
apply AssumeRoleWithSAML @positional(["RoleArn"])
apply AssumeRoleWithWebIdentity @positional(["RoleArn"])
apply AssumeRoot @positional(["TargetPrincipal"])
apply DecodeAuthorizationMessage @positional(["EncodedMessage"])
apply GetAccessKeyInfo @positional(["AccessKeyId"])
apply GetCertificate @positional(["CertificateSigningRequest"])
apply GetDelegatedAccessToken @positional(["TradeInToken"])
apply GetFederationToken @positional(["Name"])
apply GetTrustBundles @positional(["ProviderArn"])
apply IssueWorkloadIdentityContext @positional(["AttestationDocument"])
