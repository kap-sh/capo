$version: "2.0"

namespace com.amazonaws.bedrockagentruntime

use capo#positional

apply CheckIngestedDocumentAcl @positional(["knowledgeBaseId", "dataSourceId"])
apply CreateInvocation @positional(["sessionIdentifier"])
apply DeleteAgentMemory @positional(["agentId", "agentAliasId"])
apply DeleteSession @positional(["sessionIdentifier"])
apply EndSession @positional(["sessionIdentifier"])
apply GetAgentMemory @positional(["agentId", "agentAliasId"])
apply GetDocumentContent @positional(["knowledgeBaseId", "dataSourceId"])
apply GetExecutionFlowSnapshot @positional(["flowIdentifier", "flowAliasIdentifier"])
apply GetFlowExecution @positional(["flowIdentifier", "flowAliasIdentifier"])
apply GetIngestedDocumentAcl @positional(["knowledgeBaseId", "dataSourceId"])
apply GetInvocationStep @positional(["invocationStepId"])
apply GetSession @positional(["sessionIdentifier"])
apply InvokeAgent @positional(["agentId", "agentAliasId"])
apply InvokeFlow @positional(["flowIdentifier", "flowAliasIdentifier"])
apply ListFlowExecutionEvents @positional(["flowIdentifier", "flowAliasIdentifier"])
apply ListFlowExecutions @positional(["flowIdentifier"])
apply ListInvocationSteps @positional(["sessionIdentifier"])
apply ListInvocations @positional(["sessionIdentifier"])
apply ListTagsForResource @positional(["resourceArn"])
apply PutInvocationStep @positional(["sessionIdentifier", "invocationIdentifier"])
apply Retrieve @positional(["knowledgeBaseId"])
apply StartFlowExecution @positional(["flowIdentifier", "flowAliasIdentifier"])
apply StopFlowExecution @positional(["flowIdentifier", "flowAliasIdentifier"])
apply TagResource @positional(["resourceArn"])
apply UntagResource @positional(["resourceArn"])
apply UpdateSession @positional(["sessionIdentifier"])
