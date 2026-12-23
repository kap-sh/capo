"""Generated from Smithy shape ``com.amazonaws.account#PhoneNumberVerificationStatus``."""

from typing import TypeAlias

"""<p>The status of phone number verification for an Amazon Web Services account's primary contact phone number. Valid values:</p> <ul> <li> <p> <code>PENDING</code>: A verification code has been sent and is awaiting entry. Returned by <a>SendPhoneNumberVerification</a>.</p> </li> <li> <p> <code>VERIFIED</code>: The phone number currently on file is verified.</p> </li> <li> <p> <code>UNVERIFIED</code>: The phone number currently on file isn't verified.</p> </li> <li> <p> <code>NOT_SUPPORTED</code>: Phone number verification isn't available for this account.</p> </li> </ul>"""
PhoneNumberVerificationStatus: TypeAlias = str
