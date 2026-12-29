$version: "2.0"

namespace com.amazonaws.bedrockdataautomation

use capo#positional

apply CopyBlueprintStage @positional(["blueprintArn"])
apply CreateBlueprint @positional(["blueprintName"])
apply CreateBlueprintVersion @positional(["blueprintArn"])
apply CreateDataAutomationLibrary @positional(["libraryName"])
apply CreateDataAutomationProject @positional(["projectName"])
apply DeleteBlueprint @positional(["blueprintArn"])
apply DeleteDataAutomationLibrary @positional(["libraryArn"])
apply DeleteDataAutomationProject @positional(["projectArn"])
apply GetBlueprint @positional(["blueprintArn"])
apply GetBlueprintOptimizationStatus @positional(["invocationArn"])
apply GetDataAutomationLibrary @positional(["libraryArn"])
apply GetDataAutomationLibraryEntity @positional(["libraryArn"])
apply GetDataAutomationLibraryIngestionJob @positional(["libraryArn", "jobArn"])
apply GetDataAutomationProject @positional(["projectArn"])
apply InvokeDataAutomationLibraryIngestionJob @positional(["libraryArn"])
apply ListDataAutomationLibraryEntities @positional(["libraryArn"])
apply ListDataAutomationLibraryIngestionJobs @positional(["libraryArn"])
apply ListTagsForResource @positional(["resourceARN"])
apply TagResource @positional(["resourceARN"])
apply UntagResource @positional(["resourceARN"])
apply UpdateBlueprint @positional(["blueprintArn"])
apply UpdateDataAutomationLibrary @positional(["libraryArn"])
apply UpdateDataAutomationProject @positional(["projectArn"])
