"""Generated from Smithy shape ``com.amazonaws.sesv2#DefaultContactSubscriptionStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The default subscription status of a contact. It determines the subscription status of the contact for a topic whose <code>SubscriptionManagement</code> is <code>ENABLED</code> and for which the contact has no explicit preference. It also determines whether an email whose <code>ListManagementOptions</code> names the contact list and no topic reaches the contact.</p> <ul> <li> <p> <code>INHERIT</code> – The <code>DefaultSubscriptionStatus</code> of the topic applies, and an email that names no topic reaches the contact.</p> </li> <li> <p> <code>OPT_OUT</code> – Only explicit opt-ins count. A topic for which the contact has no explicit preference is treated as <code>OPT_OUT</code>, an email that names no topic doesn't reach the contact, and <code>TopicDefaultPreferences</code> is empty.</p> </li> </ul> <p> <code>UnsubscribeAll</code> and explicit topic preferences apply with either value. For emails on a topic whose <code>SubscriptionManagement</code> is <code>DISABLED</code>, Amazon SES doesn't check this value. Sending an email never changes this value. The <code>TopicFilter</code> of <code>ListContacts</code> doesn't use this value.</p> <p>A contact that Amazon SES adds to a contact list from an email on a topic whose <code>SubscriptionManagement</code> is <code>DISABLED</code> has the value <code>OPT_OUT</code>. Amazon SES deletes that contact at its <code>ContactExpiryTime</code>, unless you set the value to <code>INHERIT</code> or the contact opts in to a topic.</p>"""
DefaultContactSubscriptionStatus: TypeAlias = Literal[
    "INHERIT",
    "OPT_OUT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultContactSubscriptionStatus) -> str:
    return value


def _deserialize_json(data: str) -> DefaultContactSubscriptionStatus:
    return cast(DefaultContactSubscriptionStatus, data)
