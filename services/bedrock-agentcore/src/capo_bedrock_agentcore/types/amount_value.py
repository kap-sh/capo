"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#AmountValue``."""

from typing import TypeAlias

"""<p>The numeric value of a monetary amount, as a decimal string with at most 18 digits before the decimal point and at most 18 digits after it. Scientific notation isn't supported. Operations can apply stricter limits on the number of decimal places and on the maximum value.</p>"""
AmountValue: TypeAlias = str
