$version: "2.0"

namespace com.amazonaws.interconnect

use capo#positional

apply AcceptConnectionProposal @positional(["activationKey"])
apply DeleteConnection @positional(["identifier"])
apply DescribeConnectionProposal @positional(["activationKey"])
apply GetConnection @positional(["identifier"])
apply GetEnvironment @positional(["id"])
apply GetPartnerAvailabilitySearch @positional(["searchIdentifier"])
apply ListAttachPoints @positional(["environmentId"])
apply ListTagsForResource @positional(["arn"])
apply TagResource @positional(["arn"])
apply UntagResource @positional(["arn"])
apply UpdateConnection @positional(["identifier"])
