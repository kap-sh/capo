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

/// The value a client sends for an argument the caller leaves out. In languages that have such a
/// thing, it is the argument's default.
///
/// Smithy's `@default` can't do this: clients ignore it on an operation's input, so that the service
/// can change it. This one is for a value that is part of the API and stays.
@trait(selector: "operation -[input]-> structure > member :test(> :is(string, number, boolean))")
document clientDefault
