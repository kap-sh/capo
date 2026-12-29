# Our additions to AWS's models

`smithy-models/` holds AWS's own files, and the next sync overwrites any change to them. What we want to add to a model goes here, in a file named after it: `glacier.smithy` is added to `smithy-models/glacier.json`.

The generator's `scripts/gen-<service>` picks the file up from this checkout, and `smithy build` puts the two together.

```smithy
$version: "2.0"

namespace com.amazonaws.glacier

apply ListVaultsInput$limit @recommended(reason: "Vaults come in pages")
```

`traits.smithy` defines the traits of our own.

- A file can add traits, Smithy's or our own, but not change or remove what AWS wrote.
- The generator has to know a trait for it to do anything.
- If AWS renames a shape a file names, or gives the same trait another value, the build fails. Then the file needs an update.

## `@positional`

The arguments of an operation that can be passed by position, in this order:

```smithy
apply GetObject @positional(["Bucket", "Key"])
```

All others are passed by name, also the required ones. An operation without a list takes everything by name.

What gets a position is what a reader expects there without looking it up:

- What the operation works on: its name, ID, ARN or URL, or a list of those. For something new, its name.
- A second one only if the two belong together: a thing after what it's in (`Bucket`, `Key`), a message after its queue, a value after its name. Never a third.
- Not settings, flags, structures, roles, credentials, ETags or client tokens, required or not.

If in doubt, leave it out. A name can be added at the end of a list later, but to remove or move one breaks the callers' code.

For now only the services people use most have lists.

## `@clientDefault`

What the client sends for an argument the caller leaves out:

```smithy
apply ListVaultsInput$accountId @clientDefault("-")
```

This makes it `account_id: str = "-"`, also if AWS requires it.

Use it only for a value that is part of the API and won't change, like `-` for the caller's own account. Not for the defaults AWS documents, like a page size: the service fills those in, and AWS can change them.
