$version: "2.0"

/// Traits of our own. The generator knows them, AWS's models don't use them.
namespace capo

/// The arguments of an operation that can be passed by position, in this order, in languages
/// that have such a thing. All others are passed by name.
///
/// It is written down, and not taken from `@required`: what a call needs is not always what a
/// reader expects without a name, and AWS changes what is required.
@trait(selector: "operation")
@uniqueItems
list positional {
    member: String
}
