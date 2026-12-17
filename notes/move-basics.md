# Move basics I keep forgetting

- Abilities: `copy`, `drop`, `store`, `key`. A struct with `key` must start with `id: UID`.
- Resources cannot be copied or dropped unless the abilities say so, which is the point of the language.
- `entry` functions are callable directly from a transaction; `public` ones are callable from other modules.
- `init` runs once at publish time and is the usual place to create shared objects.
