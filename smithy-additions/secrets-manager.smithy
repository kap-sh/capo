$version: "2.0"

namespace com.amazonaws.secretsmanager

use capo#positional

apply AssociateCrossAccountReplica @positional(["SecretId"])
apply CancelRotateSecret @positional(["SecretId"])
apply CreateSecret @positional(["Name"])
apply DeleteResourcePolicy @positional(["SecretId"])
apply DeleteSecret @positional(["SecretId"])
apply DescribeSecret @positional(["SecretId"])
apply DisassociateCrossAccountReplica @positional(["SecretId"])
apply GetResourcePolicy @positional(["SecretId"])
apply GetSecretValue @positional(["SecretId"])
apply ListResourcePolicies @positional(["SecretId"])
apply ListSecretVersionIds @positional(["SecretId"])
apply PutResourcePolicy @positional(["SecretId"])
apply PutSecretValue @positional(["SecretId"])
apply RemoveRegionsFromReplication @positional(["SecretId"])
apply ReplicateSecretToRegions @positional(["SecretId"])
apply RestoreSecret @positional(["SecretId"])
apply RotateSecret @positional(["SecretId"])
apply StopReplicationToReplica @positional(["SecretId"])
apply TagResource @positional(["SecretId"])
apply UntagResource @positional(["SecretId"])
apply UpdateSecret @positional(["SecretId"])
apply UpdateSecretVersionStage @positional(["SecretId"])
apply ValidateResourcePolicy @positional(["ResourcePolicy"])
