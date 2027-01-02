"""Generated from Smithy shape ``com.amazonaws.cloudsearch#OptionState``."""

from typing import Literal, TypeAlias, cast

from capo_cloudsearch._protocol.xml import Element

"""<p>The state of processing a change to an option. One of:</p> <ul> <li>RequiresIndexDocuments: The option's latest value will not be deployed until <a>IndexDocuments</a> has been called and indexing is complete.</li> <li>Processing: The option's latest value is in the process of being activated.</li> <li>Active: The option's latest value is fully deployed. </li> <li>FailedToValidate: The option value is not compatible with the domain's data and cannot be used to index the data. You must either modify the option value or update or remove the incompatible documents.</li> </ul>"""
OptionState: TypeAlias = Literal[
    "RequiresIndexDocuments",
    "Processing",
    "Active",
    "FailedToValidate",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> OptionState:
    return cast(OptionState, text)


def _deserialize_query(el: Element) -> OptionState:
    return _from_query_text(el.text or "")
