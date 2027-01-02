"""Generated from Smithy shape ``com.amazonaws.chatbot#AccountPreferences``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chatbot.types.boolean_account_preference


class AccountPreferences(TypedDict, closed=True):
    user_authorization_required: NotRequired[
        "capo_chatbot.types.boolean_account_preference.BooleanAccountPreference"
    ]
    """<p>Enables use of a user role requirement in your chat configuration.</p>"""
    training_data_collection_enabled: NotRequired[
        "capo_chatbot.types.boolean_account_preference.BooleanAccountPreference"
    ]
    """<p>Turns on training data collection.</p> <p>This helps improve the AWS Chatbot experience by allowing AWS Chatbot to store and use your customer information, such as AWS Chatbot configurations, notifications, user inputs, AWS Chatbot generated responses, and interaction data. This data helps us to continuously improve and develop Artificial Intelligence (AI) technologies. Your data is not shared with any third parties and is protected using sophisticated controls to prevent unauthorized access and misuse. AWS Chatbot does not store or use interactions in chat channels with Amazon Q for training AI technologies for AWS Chatbot. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountPreferences:
    out: AccountPreferences = {}  # type: ignore[typeddict-item]
    if data.get("UserAuthorizationRequired") is not None:
        out["user_authorization_required"] = data["UserAuthorizationRequired"]
    if data.get("TrainingDataCollectionEnabled") is not None:
        out["training_data_collection_enabled"] = data["TrainingDataCollectionEnabled"]
    return out
