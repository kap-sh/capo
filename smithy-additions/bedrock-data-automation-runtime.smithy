$version: "2.0"

namespace com.amazonaws.bedrockdataautomationruntime

use capo#positional

apply GetDataAutomationStatus @positional(["invocationArn"])
apply ListTagsForResource @positional(["resourceARN"])
apply TagResource @positional(["resourceARN"])
apply UntagResource @positional(["resourceARN"])
