$version: "2.0"

namespace com.amazonaws.bedrockruntime

use capo#positional

apply ApplyGuardrail @positional(["guardrailIdentifier"])
apply Converse @positional(["modelId"])
apply ConverseStream @positional(["modelId"])
apply CountTokens @positional(["modelId"])
apply GetAsyncInvoke @positional(["invocationArn"])
apply InvokeModel @positional(["modelId"])
apply InvokeModelWithBidirectionalStream @positional(["modelId"])
apply InvokeModelWithResponseStream @positional(["modelId"])
apply StartAsyncInvoke @positional(["modelId"])
