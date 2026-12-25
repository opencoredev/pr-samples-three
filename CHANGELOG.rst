Changelog
---------

3.12.0 (unreleased)
*******************

Features:

- Add ``validate.And`` ([ref]).
  Thanks [ref] for the suggestion.
- Let ``Field``s be accessed by name as ``Schema`` attributes ([ref]).

Other changes:

- Improve types in ``marshmallow.validate`` ([ref]).
- Make `marshmallow.validate.Validator` an abstract base class ([ref]).
- Remove unnecessary list cast ([ref]).

3.11.1 (2021-03-29)
*******************

Bug fixes:

- Fix treatment of dotted keys when unknown=INCLUDE ([ref]).
  Thanks [ref] for reporting and thanks [ref] for the fix ([ref]).

3.11.0 (2021-03-28)
*******************

Features:

- Add ``fields.IPInterface``, ``fields.IPv4Interface``, and
  ``IPv6Interface`` ([ref]). Thanks [ref]
  for the suggestion and the PR.
- Raise ``AttributeError`` for missing methods when using ``fields.Method`` ([ref]).
  Thanks [ref].

Other changes:

- Remove unnecessary ``hasattr`` and ``getattr`` checks in ``Field`` ([ref]).

3.10.0 (2020-12-19)
*******************

Deprecations:

- Passing field metadata via keyword arguments is deprecated and will be
  removed in marshmallow 4 ([ref]). Use the explicit `metadata=...`
  argument instead. Thanks [ref].

3.9.1 (2020-11-07)
******************

Bug fixes:

- Cast to mapping type in ``Mapping.serialize`` and ``Mapping.deserialize``
  ([ref]).
- Fix bug letting ``Dict`` pass invalid dict on deserialization when no key or
  value ``Field`` is specified ([ref]).

3.9.0 (2020-10-31)
******************

Features:

- Add ``format`` argument to ``fields.Time`` and ``timeformat`` *class Meta* option ([ref]).
  Thanks [ref] for the suggestion and thanks [ref] for the PR.

Other changes:

- Remove usage of implicit ``typing.Optional`` ([ref]).
  Thanks [ref] for the PR.

3.8.0 (2020-09-16)
******************

Features:

- Add ``fields.IP``, ``fields.IPv4`` and ``fields.IPv6`` ([ref]). Thanks
  [ref] for the PR.

Bug fixes:

- Fix typing in ``AwareDateTime`` ([ref]). Thanks [ref] for
  reporting.

3.7.1 (2020-07-20)
******************

Bug fixes:

- ``fields.Boolean`` correctly serializes non-hashable types ([ref]).
  Thanks [ref] for the PR.

3.7.0 (2020-07-08)
******************

Deprecations:

- `marshmallow.pprint` is deprecated and will be removed in marshmallow 4 ([ref]).

Support:

- Document ``default_error_messages`` on field classes ([ref]). Thanks [ref].

Bug fixes:

- Fix passing ``only`` and ``exclude`` to ``Nested`` with an ordered ``Schema`` ([ref]).
  Thanks [ref] for the PR.

3.6.1 (2020-06-02)
******************

No code changes--only docs and contributor-facing updates in this release.

Support:

- Documentation: improve custom fields example ([ref]).
  Thanks [ref] for reporting the problem with the
  old example and thanks [ref] for the PR.
- Documentation: Split up API reference into multiple pages and
  add summary tables ([ref]). Thanks [ref] for the PR.

3.6.0 (2020-05-08)
******************

Features:

- Add ``validate.ContainsNoneOf`` ([ref]).
  Thanks [ref] for the suggestion and the PR.


3.5.2 (2020-04-30)
******************

Bug fixes:

- Fix typing in ``class_registry`` ([ref]). Thanks [ref].

3.5.1 (2020-03-05)
******************

Bug fixes:

- Includes bug fix from 2.21.0.

3.5.0 (2020-02-19)
******************

Bug fixes:

- Fix list of nullable nested fields ``List(Nested(Field, allow_none=True)``
  ([ref]). Because this fix reverts an optimization introduced to
  speed-up serialization and deserialization of lists of nested fields, a
  negative impact on performance in this specific case is expected.

3.4.0 (2020-02-02)
******************

Features:

- Improve type coverage ([ref]). Thanks [ref].

Bug fixes:

- Fix typing for ``data`` param of ``Schema.load`` and ``ValidationError`` ([ref]).
  Thanks [ref] for reporting and thanks [ref] for the PR.

Other changes:

- Remove unnecessary typecasts ([ref]). Thanks [ref].
- Remove useless ``_serialize`` override in ``UUID`` field ([ref]).

3.3.0 (2019-12-05)
******************

Features:

- ``fields.Nested`` may take a callable that returns a schema instance.
  Use this to resolve order-of-declaration issues when schemas nest each other ([ref]).

.. code-block:: python

    # <3.3
    class AlbumSchema(Schema):
        title = fields.Str()
        artist = fields.Nested("ArtistSchema", only=("name",))


    class ArtistSchema(Schema):
        name = fields.Str()
        albums = fields.List(fields.Nested(AlbumSchema))


    # >=3.3
    class AlbumSchema(Schema):
        title = fields.Str()
        artist = fields.Nested(lambda: ArtistSchema(only=("name",)))


    class ArtistSchema(Schema):
        name = fields.Str()
        albums = fields.List(fields.Nested(AlbumSchema))

Deprecations:

- Passing the string ``"self"`` to ``fields.Nested`` is deprecated.
  Use a callable instead.

.. code-block:: python

    from marshmallow import Schema, fields

    # <3.3
    class PersonSchema(Schema):
        partner = fields.Nested("self", exclude=("partner",))
        friends = fields.List(fields.Nested("self"))


    # >=3.3
    class PersonSchema(Schema):
        partner = fields.Nested(lambda: PersonSchema(exclude=("partner")))
        friends = fields.List(fields.Nested(lambda: PersonSchema()))

Other changes:

- Fix typing for ``Number._format_num`` ([ref]). Thanks [ref].
- Make mypy stricter and remove dead code ([ref]). Thanks again, [ref].

3.2.2 (2019-11-04)
******************

Bug fixes:

- Don't load fields for which ``load_only`` and ``dump_only`` are both ``True`` ([ref]).
- Fix types in ``marshmallow.validate`` ([ref]).

Support:

- Test against Python 3.8 ([ref]).

3.2.1 (2019-09-30)
++++++++++++++++++

Bug fixes:

- Fix typing for ``Schema.dump[s]`` ([ref]).

3.2.0 (2019-09-17)
++++++++++++++++++

Features:

- Add type annotations to ``marshmallow.schema`` and ``marshmallow.validate`` ([ref], [ref]).

Bug fixes:

- Fix compatibility with Python < 3.5.3 ([ref]). Thanks [ref] for reporting.

Refactoring:

- Remove unnecessary ``BaseSchema`` superclass ([ref]).

3.1.1 (2019-09-16)
++++++++++++++++++

Bug fixes:

- Restore inheritance hierarchy of ``Number`` fields ([ref]).
  ``fields.Integer`` and ``fields.Decimal`` inherit from ``fields.Number``.
- Fix bug that raised an uncaught error when a nested schema instance had an unpickleable object in its context ([ref]).
  Thanks [ref] for reporting.

3.1.0 (2019-09-15)
++++++++++++++++++

Features:

- Add more type annotations ([ref]).
  Type information is distributed per `PEP 561 <https://www.python.org/dev/peps/pep-0561/>`_ .
  Thanks [ref] for helping with this.

Bug fixes:

- Includes bug fix from 2.20.5.

3.0.5 (2019-09-12)
++++++++++++++++++

Bug fixes:

- Fix bug that raised an uncaught error when passing both a schema instance and ``only`` to ``Nested`` ([ref]).
  This bug also affected passing a schema instance to ``fields.Pluck``.


3.0.4 (2019-09-11)
++++++++++++++++++

Bug fixes:

- Fix propagating dot-delimited `only` and `exclude` parameters to nested schema instances ([ref]).
- Includes bug fix from 2.20.4 ([ref]).

3.0.3 (2019-09-04)
++++++++++++++++++

Bug fixes:

- Handle when ``data_key`` is an empty string ([ref]).
  Thanks [ref] for reporting.

3.0.2 (2019-09-04)
++++++++++++++++++

Bug fixes:

- Includes bug fix from 2.20.3 ([ref]).
- Fix incorrect ``super()`` call in ``SchemaMeta.__init__`` ([ref]).

3.0.1 (2019-08-21)
++++++++++++++++++

Bug fixes:

- Fix bug when nesting ``fields.DateTime`` within ``fields.List`` or ``fields.Tuple`` ([ref]).
  This bug was introduced in 3.0.0rc9. Thanks [ref] for reporting.

3.0.0 (2019-08-18)
++++++++++++++++++

Features:

- Optimize ``List(Nested(...))`` ([ref]).
- Minor performance improvements and cleanup ([ref]).
- Add ``Schema.from_dict`` ([ref]).

Deprecations/Removals:

- ``Field.fail`` is deprecated. Use ``Field.make_error`` instead.
- Remove UUID validation from ``fields.UUID``, for consistency with other fields ([ref]).

Support:

- Various docs improvements ([ref]).

3.0.0rc9 (2019-07-31)
+++++++++++++++++++++

Features:

- *Backwards-incompatible*: Validation does not occur on serialization ([ref]).
  This significantly improves serialization performance.
- *Backwards-incompatible*: ``DateTime`` does not affect timezone information
  on serialization and deserialization ([ref], [ref]).
- Add ``NaiveDateTime`` and ``AwareDateTime`` to enforce timezone awareness
  ([ref], [ref]).
- *Backwards-incompatible*: ``List`` does not wrap single values in a list on
  serialization ([ref]).
- *Backwards-incompatible*: ``Schema.handle_error`` receives ``many`` and ``partial`` as keyword arguments ([ref]).
- Use `raise from` more uniformly to improve stack traces ([ref]).
- Rename ``Nested.__schema`` to ``Nested._schema`` to prevent name mangling ([ref]).
- Performance improvements ([ref]).

Deprecations/Removals:

- ``LocalDateTime`` is removed ([ref]).
- ``marshmallow.utils.utc`` is removed. Use ``datetime.timezone.utc`` instead.

Bug fixes:

- Fix behavior of `List(Nested("self"))` (`[ref] (comment) <[ref]>`_).

Support:

- Document usage of  `validate.Regexp`'s usage `re.search` ([ref]). Thanks [ref].

3.0.0rc8 (2019-07-04)
+++++++++++++++++++++

Features:

- Propagate ``only`` and ``exclude`` parameters to ``Nested`` fields
  within ``List`` and ``Dict`` ([ref], [ref]).
- Use ``email.utils.parsedate_to_datetime`` instead of conditionally
  using dateutil for parsing RFC dates ([ref]).
- Use internal util functions instead of conditionally using dateutil
  for parsing  ISO 8601 datetimes, dates and times. Timezone info is now
  correctly deserialized whether or not dateutil is installed. ([ref])
- Improve error messages for ``validate.Range``.
- Use ``raise from error`` for better stack traces ([ref]). Thanks
  [ref].
- python-dateutil is no longer used. This resolves the inconsistent behavior
  based on the presence of python-dateutil ([ref], [ref]).

Bug fixes:

- Fix method resolution for ``__init__`` method of ``fields.Email`` and
  ``fields.URL`` ([ref]). Thanks [ref] for the catch and patch.
- Includes bug fixes from 2.19.4 and 2.19.5.

Other changes:

- *Backwards-incompatible*: Rename ``fields.List.container`` to ``fields.List.inner``,
  ``fields.Dict.key_container`` to ``fields.Dict.key_field``, and
  ``fields.Dict.value_container`` to ``fields.Dict.value_field``.
- Switch to Azure Pipelines for CI ([ref]).

3.0.0rc7 (2019-06-15)
+++++++++++++++++++++

Features:

- *Backwards-incompatible*: ``many`` is passed as a keyword argument to methods decorated with
  ``pre_load``, ``post_load``, ``pre_dump``, ``post_dump``,
  and ``validates_schema``. ``partial`` is passed as a keyword argument to
  methods decorated with ``pre_load``, ``post_load`` and ``validates_schema``.
  ``**kwargs`` should be added to all decorated methods.
- Add ``min_inclusive`` and ``max_exclusive`` parameters to
  ``validate.Range`` ([ref]). Thanks [ref] for the PR.

Bug fixes:

- Fix propagation of "partial" to Nested containers (part of [ref]).
- Includes bug fix from 2.19.3.

Other changes:

- *Backwards-incompatible*: Use keyword-only arguments ([ref]).

3.0.0rc6 (2019-05-05)
+++++++++++++++++++++

Support:

- *Backwards-incompatible*: Remove support for Python 2 ([ref]).
  Only Python>=3.5 is supported.
  Thank you [ref] for the suggestion and the PR.
- *Backwards-incompatible*: Remove special-casing in ``fields.List`` and
  ``fields.Tuple`` for accessing nested attributes ([ref]).
  Use ``fields.List(fields.Pluck(...))`` instead.
- Add ``python_requires`` to ``setup.py`` ([ref]).
  Thanks [ref].
- Upgrade syntax with ``pyupgrade`` in pre-commit ([ref]). Thanks
  again [ref].

3.0.0rc5 (2019-03-30)
+++++++++++++++++++++

Features:

- Allow input value to be included in error messages
  for a number of fields ([ref]). Thanks [ref] for the PR.
- Improve default error messages for ``OneOf`` and ``ContainsOnly``
  ([ref]). Thanks [ref] for the suggestion
  and [ref] for the PR.

Deprecations/Removals:

- Remove ``fields.FormattedString`` ([ref]). Use
  ``fields.Function`` or ``fields.Method`` instead.

Bug fixes:

- Includes bug fix from 2.19.2.

3.0.0rc4 (2019-02-08)
+++++++++++++++++++++

Features:

- Add ``fields.Tuple`` ([ref]) Thanks [ref] for the PR.
- Add ``fields.Mapping``, which makes it easier to support other
  mapping types (e.g. ``OrderedDict``)  ([ref]).
  Thank [ref] for the suggestion and the PR.

3.0.0rc3 (2019-01-13)
+++++++++++++++++++++

Features:

- Make the error messages for "unknown fields" and "invalid data type"
  configurable ([ref]). Thanks [ref] for the PR.
- ``fields.Boolean`` parses ``"yes"``/``"no"`` values ([ref]).
  Thanks [ref].

Other changes:

- *Backwards-incompatible with previous 3.x versions*: Change ordering
  of ``keys`` and ``values`` arguments to ``fields.Dict``.
- Remove unused code in `marshmallow.utils`: ``is_indexable_but_not_string``,
  ``float_to_decimal``, ``decimal_to_fixed``, ``from_iso`` ([ref]).
- Remove unused ``marshmallow.compat.string_types``.

Bug fixes:

- Includes bug fix from 2.18.0.

3.0.0rc2 (2019-01-03)
+++++++++++++++++++++

Features:

- Add ``register`` *class Meta* option to allow bypassing marshmallow's
  internal class registry when memory usage is critical ([ref]).

Bug fixes:

- Fix serializing dict-like objects with properties ([ref]).
  Thanks [ref] for the fix.
- Fix populating ``ValidationError.valid_data`` for ``List`` and
  ``Dict`` fields ([ref]).

Other changes:

- Add ``marshmallow.__version_info__`` ([ref]).
- Remove the ``marshmallow.marshalling`` internal module ([ref]).
- A ``ValueError`` is raised when the ``missing`` parameter is passed
  for required fields ([ref]).
- Extra keyword arguments passed to ``ValidationError`` in validators
  are no longer passed to the final ``ValidationError`` raised upon
  validation completion ([ref]).

3.0.0rc1 (2018-11-29)
+++++++++++++++++++++

Features:

- *Backwards-incompatible*: Rework ``ValidationError`` API.
  It now expects a single field name, and error structures are merged
  in the final ``ValidationError`` raised when validation completes.
  This allows schema-level validators to raise errors for individual
  fields ([ref]). Thanks [ref] for
  writing the original ``merge_errors`` implementation in [ref] and thanks
  [ref] for completing the implementation in [ref].

Bug fixes:

- Fix ``TypeError`` when serializing ``None`` with ``Pluck`` ([ref]).
  Thanks [ref] for the catch and patch.

3.0.0b20 (2018-11-01)
+++++++++++++++++++++

Bug fixes:

- Includes bug fixes from 2.16.2 and 2.16.3.

3.0.0b19 (2018-10-24)
+++++++++++++++++++++

Features:

- Support partial loading of nested fields ([ref]). Thanks
  [ref] for the PR. *Note*: Subclasses of ``fields.Nested``
  now take an additional ``partial`` parameter in the ``_deserialize``
  method.

Bug fixes:

- Restore ``Schema.TYPE_MAPPING``, which was removed in 3.0.0b17 ([ref]).

Other changes:

- *Backwards-incompatible*: ``_serialize`` and ``_deserialize`` methods of
all ``fields.Field`` subclasses must accept ``**kwargs`` ([ref]).


3.0.0b18 (2018-10-15)
+++++++++++++++++++++

Bug fixes:

- Fix ``Date`` deserialization when using custom format ([ref]). Thanks
  [ref] for reporting.

Deprecations/Removals:

- ``prefix`` parameter or ``Schema`` class is removed ([ref]). The same
  can be achieved using a ``@post_dump`` method.


3.0.0b17 (2018-10-13)
+++++++++++++++++++++

Features:

- Add ``format`` option to ``Date`` field ([ref]).
- *Backwards-incompatible*: Rename ``DateTime``'s ``dateformat`` Meta option
  to ``datetimeformat``. ``dateformat`` now applies to ``Date`` ([ref]).
  Thanks [ref] for implementing these changes.
- Enforce ISO 8601 when deserializing date and time ([ref]).
  Thanks [ref] for the report and the work on the PR.
- *Backwards-incompatible*: Raise ``ValueError`` on ``Schema`` instantiation in
  case of ``attribute`` or ``data_key`` collision ([ref]).

Bug fixes:

- Fix inconsistencies in field inference by refactoring the inference feature
  into a dedicated field ([ref]). Thanks [ref] for the PR.
- When ``unknown`` is not passed to ``Nested``, default to nested ``Schema``
  ``unknown`` meta option rather than ``RAISE`` ([ref]).
  Thanks [ref] for the PR.
- Fix loading behavior of ``fields.Pluck`` ([ref]).
- Includes bug fix from 2.16.0.

3.0.0b16 (2018-09-20)
+++++++++++++++++++++

Bug fixes:

- Fix ``root`` attribute for nested container fields
  on inheriting schemas ([ref]). Thanks [ref]
  for reporting.

3.0.0b15 (2018-09-18)
+++++++++++++++++++++

Bug fixes:

- Raise ``ValidationError`` instead of ``TypeError`` when non-iterable types are
  validated with ``many=True`` ([ref]).
- ``many=True`` no longer iterates over ``str`` and ``collections.abc.Mapping`` objects and instead
  raises a ``ValidationError`` with ``{'_schema': ['Invalid input type.']}`` ([ref]).
- Return ``[]`` as ``ValidationError.valid_data`` instead of ``{}`` when
  ``many=True`` ([ref]).

Thanks [ref] for implementing these changes.

3.0.0b14 (2018-09-15)
+++++++++++++++++++++

Features:

- Add ``fields.Pluck`` for serializing a single field from a nested object
  ([ref]). Thanks [ref] for the feedback and [ref]
  for the implementation.
- *Backwards-incompatible*: Passing a string argument as ``only`` to
  ``fields.Nested`` is no longer supported. Use ``fields.Pluck`` instead
  ([ref]).
- Raise a `StringNotCollectionError` if ``only`` or ``exclude`` is
  passed as a string to ``fields.Nested`` ([ref]).
- *Backwards-incompatible*: ``Float`` takes an ``allow_nan`` parameter to
  explicitly allow serializing and deserializing special values (``nan``,
  ``inf`` and ``-inf``). ``allow_nan`` defaults to ``False``.

Other changes:

- *Backwards-incompatible*: ``Nested`` field now defaults to ``unknown=RAISE``
  instead of ``EXCLUDE``. This harmonizes behavior with ``Schema`` that
  already defaults to ``RAISE`` ([ref]). Thanks [ref].
- Tested against Python 3.7.

3.0.0b13 (2018-08-04)
+++++++++++++++++++++

Bug fixes:

- Errors reported by a schema-level validator for a field in a ``Nested`` field
  are stored under corresponding field name, not ``_schema`` key ([ref]).
- Includes bug fix from 2.15.4.

Other changes:

- *Backwards-incompatible*: The ``unknown`` option now defaults to ``RAISE``
  (`[ref] (comment) <[ref]>`_,
  [ref]).
- *Backwards-incompatible*: When a schema error is raised with a ``dict`` as
  payload, the ``dict`` overwrites any existing error list. Before this change,
  it would be appended to the list.
- Raise a `StringNotCollectionError` if ``only`` or ``exclude`` is
  passed as a string ([ref]). Thanks [ref] for
  reporting.

3.0.0b12 (2018-07-04)
+++++++++++++++++++++

Features:

- The behavior to apply when encountering unknown fields while deserializing
  can be controlled with the ``unknown`` option ([ref],
  [ref], [ref]).
  It makes it possible to either "include", "exclude", or "raise".
  Thanks [ref] for the suggestion and thanks
  [ref] for the PR.

.. warning::

  The default for ``unknown`` will be changed to ``RAISE`` in the
  next release.

Other changes:

- *Backwards-incompatible*: Pre/Post-processors MUST return modified data.
  Returning ``None`` does not imply data were mutated ([ref]). Thanks
  [ref] for reporting.
- *Backwards-incompatible*: ``only`` and ``exclude`` are bound by
  declared and additional fields. A ``ValueError`` is raised if invalid
  fields are passed ([ref]). Thanks [ref] for reporting.
  Thanks [ref] and [ref] for the PRs.
- Format code using pre-commit ([ref]).

Deprecations/Removals:

- ``ValidationError.fields`` is removed ([ref]). Access field
  instances from ``Schema.fields``.

3.0.0b11 (2018-05-20)
+++++++++++++++++++++

Features:

- Clean up code for schema hooks ([ref]). Thanks [ref].
- Minor performance improvement from simplifying ``utils.get_value`` ([ref]). Thanks again [ref].
- Add ``require_tld`` argument to ``fields.URL`` ([ref]). Thanks
  [ref] for reporting and thanks [ref] for the PR.
- ``fields.UUID`` deserializes ``bytes`` strings using ``UUID(bytes=b'...')`` ([ref]).
  Thanks [ref] for the suggestion and the PR.

Bug fixes:

- Fields nested within ``Dict`` correctly inherit context from their
  parent schema ([ref]). Thanks [ref] for reporting
  and [ref] for the PR.
- Includes bug fix from 2.15.3.


3.0.0b10 (2018-05-10)
+++++++++++++++++++++

Bug fixes:

- Includes bugfixes from 2.15.2.

3.0.0b9 (2018-04-25)
++++++++++++++++++++

Features:

- *Backwards-incompatible*: ``missing`` and ``default`` values are
  passed in deserialized form ([ref]). Thanks [ref] for
  the suggestion and thanks [ref] for the PR.

Bug fixes:

- Includes the bugfix from 2.15.1.

3.0.0b8 (2018-03-24)
++++++++++++++++++++

Features:

- *Backwards-incompatible*: Add ``data_key`` parameter to fields for
  specifying the key in the input and output data dict. This
  parameter replaces both ``load_from`` and ``dump_to`` ([ref]).
  Thanks [ref].
- *Backwards-incompatible*: When `pass_original=True` is passed to one
  of the decorators and a collection is being (de)serialized, the
  `original_data` argument will be a single object unless
  `pass_many=True` is also passed to the decorator ([ref],
  [ref]). Thanks [ref] for the PR.
- *Backwards-incompatible*: Don't recursively check nested required
  fields when the Nested field's key is missing ([ref]). This
  reverts [ref]. Thanks [ref] reporting and thanks
  [ref] for the PR.
- *Backwards-incompatible*: Change error message collection for `Dict` field ([ref]). Note:
  this is backwards-incompatible with previous 3.0.0bX versions.
  Thanks [ref] for the report and thanks [ref] for the PR.

3.0.0b7 (2018-02-03)
++++++++++++++++++++

Features:

- *Backwards-incompatible*: Schemas are always strict ([ref]).
  The ``strict`` parameter is removed.
- *Backwards-incompatible*: `Schema().load` and `Schema().dump` return ``data`` instead of a
  ``(data, errors)`` tuple ([ref]).
- *Backwards-incomaptible*: `Schema().load(None)` raises a
  `ValidationError` ([ref]).

See :ref:`upgrading_3_0` for a guide on updating your code.

Thanks [ref] for implementing these changes.
Special thanks to [ref], [ref], and
[ref] for the discussions on these changes.


Other changes:

- *Backwards-incompatible*: Field name is not checked when ``load_from``
  is specified ([ref]). Thanks [ref].

Support:

- Add `Code of Conduct <https://marshmallow.readthedocs.io/en/dev/code_of_conduct.html>`_.


3.0.0b6 (2018-01-02)
++++++++++++++++++++

Bug fixes:

- Fixes `ValidationError.valid_data` when a nested field contains errors
  ([ref]). This bug was introduced in 3.0.0b3. Thanks
  [ref].

Other changes:

- *Backwards-incompatible*: ``Email`` and ``URL`` fields don't validate
  on serialization ([ref]). This makes them more consistent with the other
  fields and improves serialization performance. Thanks again [ref].
- ``validate.URL`` requires square brackets around IPv6 URLs ([ref]). Thanks [ref].

3.0.0b5 (2017-12-30)
++++++++++++++++++++

Features:

- Add support for structured dictionaries by providing values and keys arguments to the
  ``Dict`` field's constructor. This mirrors the ``List``
  field's ability to validate its items ([ref]). Thanks [ref].

Other changes:

- *Backwards-incompatible*: ``utils.from_iso`` is deprecated in favor of
  ``utils.from_iso_datetime`` ([ref]). Thanks [ref].

3.0.0b4 (2017-10-23)
++++++++++++++++++++

Features:

- Add support for millisecond, minute, hour, and week precisions to
  ``fields.TimeDelta`` ([ref]). Thanks [ref] for the
  suggestion and the PR.
- Includes features from release 2.14.0.


Support:

- Copyright year in docs uses CHANGELOG.rst's modified date for
  reproducible builds ([ref]). Thanks [ref].
- Test against Python 3.6 in tox. Thanks [ref].
- Fix typo in exception message ([ref]). Thanks [ref]
  for reporting and thanks [ref] for the PR.

3.0.0b3 (2017-08-20)
++++++++++++++++++++

Features:

- Add ``valid_data`` attribute to ``ValidationError``.
- Add ``strict`` parameter to ``Integer`` ([ref]). Thanks
  [ref].

Deprecations/Removals:

- Deprecate ``json_module`` option in favor of ``render_module`` ([ref], [ref]). Thanks [ref] for the suggestion.

Bug fixes:

- Includes bug fixes from releases 2.13.5 and 2.13.6.
- *Backwards-incompatible* : ``Number`` fields don't accept booleans as valid input ([ref]). Thanks [ref] for the suggestion and thanks [ref] for the PR.

Support:

- Add benchmark script. Thanks [ref].

3.0.0b2 (2017-03-19)
++++++++++++++++++++

Features:

- Add ``truthy`` and ``falsy`` params to ``fields.Boolean`` ([ref]). Thanks [ref] for the PR. Note: This is potentially a breaking change if your code passes the `default` parameter positionally. Pass `default` as a keyword argument instead, e.g. ``fields.Boolean(default=True)``.

Other changes:

- *Backwards-incompatible*: ``validate.ContainsOnly`` allows empty and duplicate values ([ref], [ref]). Thanks [ref] for the suggestion and thanks [ref] for the PR.

Bug fixes:

- Includes bug fixes from release 2.13.4.

3.0.0b1 (2017-03-10)
++++++++++++++++++++

Features:

- ``fields.Nested`` respects ``only='field'`` when deserializing ([ref]). Thanks [ref] for the suggestion and the PR.
- ``fields.Boolean`` parses ``"on"``/``"off"`` ([ref]). Thanks [ref] for the suggestion.


Other changes:

- Includes changes from release 2.13.2.
- *Backwards-incompatible*: ``skip_on_field_errors`` defaults to ``True`` for ``validates_schema`` ([ref]).

3.0.0a1 (2017-02-26)
++++++++++++++++++++

Features:

- ``dump_only`` and ``load_only`` for ``Function`` and ``Method`` are set based on ``serialize`` and ``deserialize`` arguments ([ref]).

Other changes:

- *Backwards-incompatible*: ``fields.Method`` and ``fields.Function`` no longer swallow ``AttributeErrors`` ([ref]). Thanks [ref] for the suggestion.
- *Backwards-incompatible*: ``validators.Length`` is no longer a subclass of ``validators.Range`` ([ref]). Thanks [ref] for the catch and patch.
- *Backwards-incompatible*: ``utils.get_func_args`` no longer returns bound arguments. This is consistent with the behavior of ``inspect.signature``. This change prevents a DeprecationWarning on Python 3.5 ([ref], [ref]). Thanks [ref] for the PR.
- *Backwards-incompatible*: Change the signature of ``utils.get_value`` and ``Schema.get_attribute`` for consistency with Python builtins (e.g. ``getattr``) ([ref]). Thanks [ref] for reporting and thanks [ref] for the PR.
- *Backwards-incompatible*: Don't unconditionally call callable attributes ([ref], reverts [ref]). Thanks [ref] for the suggestion.
- Drop support for Python 2.6 and 3.3.

Deprecation/Removals:

- Remove ``__error_handler__``, ``__accessor__``, ``@Schema.error_handler``, and ``@Schema.accessor``. Override ``Schema.handle_error`` and ``Schema.get_attribute`` instead.
- Remove ``func`` parameter of ``fields.Function``. Remove ``method_name`` parameter of ``fields.Method`` (issue:`325`). Use the ``serialize`` parameter instead.
- Remove ``extra`` parameter from ``Schema``. Use a ``@post_dump`` method to add additional data.

2.21.0 (2020-03-05)
+++++++++++++++++++

Bug fixes:

- Don't match string-ending newlines in ``URL`` and ``Email`` fields
  ([ref]). Thanks [ref] for the PR.

Other changes:

- Drop support for Python 3.4 ([ref]).

2.20.5 (2019-09-15)
+++++++++++++++++++

Bug fixes:

- Fix behavior when a non-list collection is passed to the ``validate`` argument of ``fields.Email`` and ``fields.URL`` ([ref]).

2.20.4 (2019-09-11)
+++++++++++++++++++

Bug fixes:

- Respect the ``many`` value on ``Schema`` instances passed to ``Nested`` ([ref]).
  Thanks [ref] for reporting.

2.20.3 (2019-09-04)
+++++++++++++++++++

Bug fixes:

- Don't swallow ``TypeError`` exceptions raised by ``Field._bind_to_schema`` or ``Schema.on_bind_field`` ([ref]).

2.20.2 (2019-08-20)
+++++++++++++++++++

Bug fixes:

- Prevent warning about importing from ``collections`` on Python 3.7
  ([ref]). Thanks [ref] for the PR.

2.20.1 (2019-08-13)
+++++++++++++++++++

Bug fixes:

- Fix bug that raised ``TypeError`` when invalid data type is
  passed to a nested schema with ``@validates`` ([ref]).

2.20.0 (2019-08-10)
+++++++++++++++++++

Bug fixes:

- Fix deprecated functions' compatibility with Python 2 ([ref]).
  Thanks [ref] for the catch and patch.
- Fix error message consistency for invalid input types on nested fields ([ref]).
  This is a backport of the fix in [ref]. Thanks [ref] for the
  thorough bug report and the PR.

Deprecation/Removal:

- Python 2.6 is no longer officially supported ([ref]).

2.19.5 (2019-06-18)
+++++++++++++++++++

Bug fixes:

- Fix deserializing ISO8601-formatted datetimes with less than 6-digit
  miroseconds ([ref]). Thanks [ref] for reporting.

2.19.4 (2019-06-16)
+++++++++++++++++++

Bug fixes:

- Microseconds no longer gets lost when deserializing datetimes without dateutil
  installed ([ref]).

2.19.3 (2019-06-15)
+++++++++++++++++++

Bug fixes:

- Fix bug where nested fields in ``Meta.exclude`` would not work on
  multiple instantiations ([ref]). Thanks [ref] for
  reporting.

2.19.2 (2019-03-30)
+++++++++++++++++++

Bug fixes:

- Handle ``OverflowError`` when (de)serializing large integers with
  ``fields.Float`` ([ref]). Thanks [ref] for the PR.

2.19.1 (2019-03-16)
+++++++++++++++++++

Bug fixes:

- Fix bug where ``Nested(many=True)`` would skip first element when
  serializing a generator ([ref]). Thanks [ref] for the
  catch and patch.

2.19.0 (2019-03-07)
+++++++++++++++++++

Deprecation/Removal:

- A `RemovedInMarshmallow3` warning is raised when using
  `fields.FormattedString`. Use `fields.Method` or `fields.Function`
  instead ([ref]).

2.18.1 (2019-02-15)
+++++++++++++++++++

Bug fixes:

- A ``ChangedInMarshmallow3Warning`` is no longer raised when
  ``strict=False`` ([ref]). Thanks [ref] for
  reporting.

2.18.0 (2019-01-13)
+++++++++++++++++++

Features:

- Add warnings for functions in ``marshmallow.utils`` that are removed in
  marshmallow 3.

Bug fixes:

- Copying ``missing`` with ``copy.copy`` or ``copy.deepcopy`` will not
  duplicate it ([ref]).

2.17.0 (2018-12-26)
+++++++++++++++++++

Features:

- Add ``marshmallow.__version_info__`` ([ref]).
- Add warnings for API that is deprecated or changed to help users
  prepare for marshmallow 3 ([ref]).

2.16.3 (2018-11-01)
+++++++++++++++++++

Bug fixes:

- Prevent memory leak when dynamically creating classes with ``type()``
  ([ref]). Thanks [ref] for writing the tests to
  reproduce this issue.

2.16.2 (2018-10-30)
+++++++++++++++++++

Bug fixes:

- Prevent warning about importing from ``collections`` on Python 3.7
  ([ref]). Thanks [ref] for reporting and
  [ref] for the PR.

2.16.1 (2018-10-17)
+++++++++++++++++++

Bug fixes:

- Remove spurious warning about implicit collection handling
  ([ref]). Thanks [ref] for reporting.

2.16.0 (2018-10-10)
+++++++++++++++++++

Bug fixes:

- Allow username without password in basic auth part of the url in
  ``fields.Url`` ([ref]). Thanks user:`alefnula` for the PR.

Other changes:

- Drop support for Python 3.3 ([ref]).

2.15.6 (2018-09-20)
+++++++++++++++++++

Bug fixes:

- Prevent ``TypeError`` when a non-collection is passed to a ``Schema`` with ``many=True``.
  Instead, raise ``ValidationError`` with ``{'_schema': ['Invalid input type.']}`` ([ref]).
- Fix ``root`` attribute for nested container fields on list
  on inheriting schemas ([ref]). Thanks [ref]
  for reporting.

These fixes were backported from 3.0.0b15 and 3.0.0b16.


2.15.5 (2018-09-15)
+++++++++++++++++++

Bug fixes:

- Handle empty SQLAlchemy lazy lists gracefully when dumping ([ref]).
  Thanks [ref] for the catch and [ref] for the patch.

2.15.4 (2018-08-04)
+++++++++++++++++++

Bug fixes:

- Respect ``load_from`` when reporting errors for ``@validates('field_name')``
  ([ref]). Thanks [ref] for the catch and patch.

2.15.3 (2018-05-20)
+++++++++++++++++++

Bug fixes:

- Fix passing ``only`` as a string to ``nested`` when the passed field
  defines ``dump_to`` ([ref], [ref]). Thanks
  [ref] for the catch and patch.

2.15.2 (2018-05-10)
+++++++++++++++++++

Bug fixes:

- Fix a race condition in validation when concurrent threads use the
  same ``Schema`` instance ([ref]). Thanks [ref] and
  [ref] for the fix.
- Fix serialization behavior of
  ``fields.List(fields.Integer(as_string=True))`` ([ref]). Thanks
  [ref] for reporting and [ref] for the fix.
- Fix behavior of ``exclude`` parameter when passed from parent to
  nested schemas ([ref]). Thanks [ref] for reporting and
  [ref] for the fix.

2.15.1 (2018-04-25)
+++++++++++++++++++

Bug fixes:

- [ref]: Fix behavior when an empty list is passed as the ``only`` argument
  ([ref]). Thanks [ref] for reporting and thanks
  [ref] for the fix.

2.15.0 (2017-12-02)
+++++++++++++++++++

Bug fixes:

- Handle ``UnicodeDecodeError`` when deserializing ``bytes`` with a
  ``String`` field ([ref]). Thanks [ref] for the
  suggestion and thanks [ref] for the PR.

2.14.0 (2017-10-23)
+++++++++++++++++++

Features:

- Add ``require_tld`` parameter to ``validate.URL`` ([ref]).
  Thanks [ref] for the suggestion and the PR.

2.13.6 (2017-08-16)
+++++++++++++++++++

Bug fixes:

- Fix serialization of types that implement `__getitem__`
  ([ref]). Thanks [ref].

2.13.5 (2017-04-12)
+++++++++++++++++++

Bug fixes:

- Fix validation of iso8601-formatted dates ([ref]). Thanks [ref] for reporting.

2.13.4 (2017-03-19)
+++++++++++++++++++

Bug fixes:

- Fix symmetry of serialization and deserialization behavior when passing a dot-delimited path to the ``attribute`` parameter of fields ([ref]). Thanks [ref] for reporting.

2.13.3 (2017-03-11)
+++++++++++++++++++

Bug fixes:

- Restore backwards-compatibility of ``SchemaOpts`` constructor ([ref]). Thanks [ref] for reporting and thanks [ref] for the fix.

2.13.2 (2017-03-10)
+++++++++++++++++++

Bug fixes:

- Fix inheritance of ``ordered`` option when ``Schema`` subclasses define ``class Meta`` ([ref]). Thanks [ref].

Support:

- Update contributing docs.

2.13.1 (2017-03-04)
+++++++++++++++++++

Bug fixes:

- Fix sorting on Schema subclasses when ``ordered=True`` ([ref]). Thanks [ref].

2.13.0 (2017-02-18)
+++++++++++++++++++

Features:

- Minor optimizations ([ref]). Thanks [ref] for the PR.

2.12.2 (2017-01-30)
+++++++++++++++++++

Bug fixes:

- Unbound fields return `None` rather returning the field itself. This fixes a corner case introduced in [ref]. Thanks [ref] for reporting and [ref] for the fix.

2.12.1 (2017-01-23)
+++++++++++++++++++

Bug fixes:

- Fix behavior when a ``Nested`` field is composed within a ``List`` field ([ref]). Thanks [ref] for reporting and [ref] for the PR.

2.12.0 (2017-01-22)
+++++++++++++++++++

Features:

- Allow passing nested attributes (e.g. ``'child.field'``) to the ``dump_only`` and ``load_only`` parameters of ``Schema`` ([ref]). Thanks [ref] for the PR.
- Add ``schemes`` parameter to ``fields.URL`` ([ref]). Thanks [ref] for the PR.

2.11.1 (2017-01-08)
+++++++++++++++++++

Bug fixes:

- Allow ``strict`` class Meta option to be overriden by constructor ([ref]). Thanks [ref] for reporting and thanks [ref] for the PR.

2.11.0 (2017-01-08)
+++++++++++++++++++

Features:

- Import ``marshmallow.fields`` in ``marshmallow/__init__.py`` to save an import when importing the ``marshmallow`` module ([ref]). Thanks [ref].

Support:

- Documentation: Improve example in "Validating Original Input Data" ([ref]). Thanks [ref].
- Test against Python 3.6.

2.10.5 (2016-12-19)
+++++++++++++++++++

Bug fixes:

- Reset user-defined kwargs passed to ``ValidationError`` on each ``Schema.load`` call ([ref]). Thanks [ref] for the catch and patch.

Support:

- Tests: Fix redefinition of ``test_utils.test_get_value()`` ([ref]). Thanks [ref].

2.10.4 (2016-11-18)
+++++++++++++++++++

Bug fixes:

- `Function` field works with callables that use Python 3 type annotations ([ref]). Thanks [ref] for reporting and thanks [ref], [ref], and [ref] for the work on the PR.

2.10.3 (2016-10-02)
+++++++++++++++++++

Bug fixes:

- Fix behavior for serializing missing data with ``Number`` fields when ``as_string=True`` is passed ([ref]). Thanks [ref] for reporting.

2.10.2 (2016-09-25)
+++++++++++++++++++

Bug fixes:

- Use fixed-point notation rather than engineering notation when serializing with ``Decimal`` ([ref]). Thanks [ref].
- Fix UUID validation on serialization and deserialization of ``uuid.UUID`` objects ([ref]). Thanks [ref].

2.10.1 (2016-09-14)
+++++++++++++++++++

Bug fixes:

- Fix behavior when using ``validate.Equal(False)`` ([ref]). Thanks [ref] for reporting and thanks [ref] for the fix.
- Fix ``strict`` behavior when errors are raised in ``pre_dump``/``post_dump`` processors ([ref]). Thanks [ref] for the catch and patch.
- Fix validation of nested fields on dumping ([ref]). Thanks again [ref].

2.10.0 (2016-09-05)
+++++++++++++++++++

Features:

- Errors raised by pre/post-load/dump methods will be added to a schema's errors dictionary ([ref]). Thanks [ref] for the suggestion and for the PR.

2.9.1 (2016-07-21)
++++++++++++++++++

Bug fixes:

- Fix serialization of ``datetime.time`` objects with microseconds ([ref]). Thanks [ref] for reporting and thanks [ref] for the fix.
- Make ``@validates`` consistent with field validator behavior: if validation fails, the field will not be included in the deserialized output ([ref]). Thanks [ref] for reporting and thanks [ref] for the fix.

2.9.0 (2016-07-06)
++++++++++++++++++

- ``Decimal`` field coerces input values to a string before deserializing to a `decimal.Decimal` object in order to avoid transformation of float values under 12 significant digits ([ref], [ref]). Thanks [ref] for the PR.

2.8.0 (2016-06-23)
++++++++++++++++++

Features:

- Allow ``only`` and ``exclude`` parameters to take nested fields, using dot-delimited syntax (e.g. ``only=['blog.author.email']``) ([ref]). Thanks [ref] and [ref] for the discussion and implementation.

Support:

- Update tasks.py for compatibility with invoke>=0.13.0. Thanks [ref].

2.7.3 (2016-05-05)
++++++++++++++++++

- Make ``field.parent`` and ``field.name`` accessible to ``on_bind_field`` ([ref]). Thanks [ref].

2.7.2 (2016-04-27)
++++++++++++++++++

No code changes in this release. This is a reupload in order to distribute an sdist for the last hotfix release. See [ref].

Support:

- Update license entry in setup.py to fix RPM distributions ([ref]). Thanks [ref] for reporting.

2.7.1 (2016-04-08)
++++++++++++++++++

Bug fixes:

- Only add Schemas to class registry if a class name is provided. This allows Schemas to be
  constructed dynamically using the ``type`` constructor without getting added to the class registry (which is useful for saving memory).

2.7.0 (2016-04-04)
++++++++++++++++++

Features:

- Make context available to ``Nested`` field's ``on_bind_field`` method ([ref]). Thanks [ref] for the PR.
- Pass through user ``ValidationError`` kwargs ([ref]). Thanks [ref] for helping implement this.

Other changes:

- Remove unused attributes ``root``, ``parent``, and ``name`` from ``SchemaABC`` ([ref]). Thanks [ref] for the PR.

2.6.1 (2016-03-17)
++++++++++++++++++

Bug fixes:

- Respect `load_from` when reporting errors for nested required fields ([ref]). Thanks [ref].

2.6.0 (2016-02-01)
++++++++++++++++++

Features:

- Add ``partial`` argument to ``Schema.validate`` ([ref]). Thanks [ref] for the PR.
- Add ``equal`` argument to ``validate.Length``. Thanks [ref].
- Collect all validation errors for each item deserialized by a ``List`` field ([ref]). Thanks [ref] for the report and the PR.

2.5.0 (2016-01-16)
++++++++++++++++++

Features:

- Allow a tuple of field names to be passed as the ``partial`` argument to ``Schema.load`` ([ref]). Thanks [ref] for the PR.
- Add ``schemes`` argument to ``validate.URL`` ([ref]).

2.4.2 (2015-12-08)
++++++++++++++++++

Bug fixes:

- Prevent duplicate error messages when validating nested collections ([ref]). Thanks [ref] for the catch and patch.

2.4.1 (2015-12-07)
++++++++++++++++++

Bug fixes:

- Serializing an iterator will not drop the first item ([ref], [ref]). Thanks [ref] for the patch. Thanks [ref] and [ref] for reporting.

2.4.0 (2015-12-06)
++++++++++++++++++

Features:

- Add ``skip_on_field_errors`` parameter to ``validates_schema`` ([ref]). Thanks [ref] for the suggestion and [ref] for the PR.

Bug fixes:

- Fix ``FormattedString`` serialization ([ref]). Thanks [ref] for reporting.
- Fix ``@validates`` behavior when used when ``attribute`` is specified and ``strict=True`` ([ref]). Thanks [ref] for reporting.

2.3.0 (2015-11-22)
++++++++++++++++++

Features:

- Add ``dump_to`` parameter to fields ([ref]). Thanks [ref] for the suggestion. Thanks [ref] and [ref] for the PRs.
- The ``deserialize`` function passed to ``fields.Function`` can optionally receive a ``context`` argument ([ref]). Thanks [ref].
- The ``serialize`` function passed to ``fields.Function`` is optional ([ref]). Thanks again [ref].
- The ``serialize`` function passed to ``fields.Method`` is optional ([ref]). Thanks [ref].

Deprecation/Removal:

- The ``func`` argument of ``fields.Function`` has been renamed to ``serialize``.
- The ``method_name`` argument of ``fields.Method`` has been renamed to ``serialize``.

``func`` and ``method_name`` are still present for backwards-compatibility, but they will both be removed in marshmallow 3.0.

2.2.1 (2015-11-11)
++++++++++++++++++

Bug fixes:

- Skip field validators for fields that aren't included in ``only`` ([ref]). Thanks [ref] for reporting and [ref] for the PR.

2.2.0 (2015-10-26)
++++++++++++++++++

Features:

- Add support for partial deserialization with the ``partial`` argument to ``Schema`` and ``Schema.load`` ([ref]). Thanks [ref].

Deprecation/Removals:

- ``Query`` and ``QuerySelect`` fields are removed.
- Passing of strings to ``required`` and ``allow_none`` is removed. Pass the ``error_messages`` argument instead.

Support:

- Add example of Schema inheritance in docs ([ref]). Thanks [ref] for the suggestion and [ref] for the PR.
- Add "Customizing Error Messages" section to custom fields docs.

2.1.3 (2015-10-18)
++++++++++++++++++

Bug fixes:

- Fix serialization of collections for which `iter` will modify position, e.g. Pymongo cursors ([ref]). Thanks [ref] for the catch and patch.

2.1.2 (2015-10-14)
++++++++++++++++++

Bug fixes:

- Fix passing data to schema validator when using ``@validates_schema(many=True)`` ([ref]). Thanks [ref] for reporting.
- Fix usage of ``@validates`` with a nested field when ``many=True`` ([ref]). Thanks [ref] for the catch and patch.

2.1.1 (2015-10-07)
++++++++++++++++++

Bug fixes:

- ``Constant`` field deserializes to its value regardless of whether its field name is present in input data ([ref]). Thanks [ref] for reporting.

2.1.0 (2015-09-30)
++++++++++++++++++

Features:

- Add ``Dict`` field for arbitrary mapping data ([ref]). Thanks [ref] for adding this and [ref] for the suggestion.
- Add ``Field.root`` property, which references the field's Schema.

Deprecation/Removals:

- The ``extra`` param of ``Schema`` is deprecated. Add extra data in a ``post_load`` method instead.
- ``UnmarshallingError`` and ``MarshallingError`` are removed.

Bug fixes:

- Fix storing multiple schema-level validation errors ([ref]). Thanks [ref] for the patch.
- If ``missing=None`` on a field, ``allow_none`` will be set to ``True``.

Other changes:

- A ``List's`` inner field will have the list field set as its parent. Use ``root`` to access the ``Schema``.

2.0.0 (2015-09-25)
++++++++++++++++++

Features:

- Make error messages configurable at the class level and instance level (``Field.default_error_messages`` attribute and ``error_messages`` parameter, respectively).

Deprecation/Removals:

- Remove ``make_object``. Use a ``post_load`` method instead ([ref]).
- Remove the ``error`` parameter and attribute of ``Field``.
- Passing string arguments to ``required`` and ``allow_none`` is deprecated. Pass the ``error_messages`` argument instead. **This API will be removed in version 2.2**.
- Remove ``Arbitrary``, ``Fixed``, and ``Price`` fields ([ref]). Use ``Decimal`` instead.
- Remove ``Select`` / ``Enum`` fields ([ref]). Use the ``OneOf`` validator instead.

Bug fixes:

- Fix error format for ``Nested`` fields when ``many=True``. Thanks [ref].
- ``pre_dump`` methods are invoked before implicit field creation. Thanks [ref] for reporting.
- Return correct "required" error message for ``Nested`` field.
- The ``only`` argument passed to a ``Schema`` is bounded by the ``fields`` option ([ref]). Thanks [ref] for the suggestion.

Changes from 2.0.0rc2:

- ``error_handler`` and ``accessor`` options are replaced with the ``handle_error`` and ``get_attribute`` methods [ref].
- Remove ``marshmallow.compat.plain_function`` since it is no longer used.
- Non-collection values are invalid input for ``List`` field ([ref]). Thanks [ref] for reporting.
- Bug fix: Prevent infinite loop when validating a required, self-nested field. Thanks [ref] for the fix.

2.0.0rc2 (2015-09-16)
+++++++++++++++++++++

Deprecation/Removals:

- ``make_object`` is deprecated. Use a ``post_load`` method instead ([ref]). **This method will be removed in the final 2.0 release**.
- ``Schema.accessor`` and ``Schema.error_handler`` decorators are deprecated. Define the ``accessor`` and ``error_handler`` class Meta options instead.

Bug fixes:

- Allow non-field names to be passed to ``ValidationError`` ([ref]). Thanks [ref] for the catch and patch.

Changes from 2.0.0rc1:

- The ``raw`` parameter of the ``pre_*``, ``post_*``, ``validates_schema`` decorators was renamed to ``pass_many`` ([ref]).
- Add ``pass_original`` parameter to ``post_load`` and ``post_dump`` ([ref]).
- Methods decorated with the ``pre_*``, ``post_*``, and ``validates_*`` decorators must be instance methods. Class methods and instance methods are not supported at this time.

2.0.0rc1 (2015-09-13)
+++++++++++++++++++++

Features:

- *Backwards-incompatible*: ``fields.Field._deserialize`` now takes ``attr`` and ``data`` as arguments ([ref]). Thanks [ref] and [ref] for the suggestion.
- Allow a ``Field's`` ``attribute`` to be modified during deserialization ([ref]). Thanks [ref].
- Allow partially-valid data to be returned for ``Nested`` fields ([ref]). Thanks [ref] for the suggestion.
- Add ``Schema.on_bind_field`` hook which allows a ``Schema`` to modify its fields when they are bound.
- Stricter validation of string, boolean, and number fields ([ref]). Thanks [ref] for the suggestion.
- Improve consistency of error messages.

Deprecation/Removals:

- ``Schema.validator``, ``Schema.preprocessor``, and ``Schema.data_handler`` are removed. Use ``validates_schema``, ``pre_load``, and ``post_dump`` instead.
- ``QuerySelect``  and ``QuerySelectList`` are deprecated ([ref]). **These fields will be removed in version 2.1.**
- ``utils.get_callable_name`` is removed.

Bug fixes:

- If a date format string is passed to a ``DateTime`` field, it is always used for deserialization ([ref]). Thanks [ref] and [ref].

Support:

- Documentation: Add "Using Context" section to "Extending Schemas" page ([ref]).
- Include tests and docs in release tarballs ([ref]).
- Test against Python 3.5.

2.0.0b5 (2015-08-23)
++++++++++++++++++++

Features:

- If a field corresponds to a callable attribute, it will be called upon serialization. Thanks [ref].
- Add ``load_only`` and ``dump_only`` class Meta options. Thanks [ref].
- If a ``Nested`` field is required, recursively validate any required fields in the nested schema ([ref]). Thanks [ref].
- Improve error message if a list of dicts is not passed to a ``Nested`` field for which ``many=True``. Thanks again [ref].

Bug fixes:

- `make_object` is only called after all validators and postprocessors have finished ([ref]). Thanks [ref] for reporting.
- If an invalid type is passed to ``Schema`` and ``strict=False``, store a ``_schema`` error in the errors dict rather than raise an exception ([ref]). Thanks [ref] for reporting.

Other changes:

- ``make_object`` is only called when input data are completely valid ([ref]). Thanks [ref] for reporting.
- Change default error messages for ``URL`` and ``Email`` validators so that they don't include user input ([ref]).
- ``Email`` validator permits email addresses with non-ASCII characters, as per RFC 6530 ([ref]). Thanks [ref] for reporting and [ref] for sending the patch.

2.0.0b4 (2015-07-07)
++++++++++++++++++++

Features:

- ``List`` field respects the ``attribute`` argument of the inner field. Thanks [ref].
- The ``container`` field ``List`` field has access to its parent ``Schema`` via its ``parent`` attribute. Thanks again [ref].

Deprecation/Removals:

- Legacy validator functions have been removed ([ref]). Use the class-based validators in ``marshmallow.validate`` instead.

Bug fixes:

- ``fields.Nested`` correctly serializes nested ``sets`` ([ref]). Thanks [ref].

Changes from 2.0.0b3:

- If ``load_from`` is used on deserialization, the value of ``load_from`` is used as the key in the errors dict ([ref]). Thanks [ref].

2.0.0b3 (2015-06-14)
+++++++++++++++++++++

Features:

- Add ``marshmallow.validates_schema`` decorator for defining schema-level validators ([ref]).
- Add ``marshmallow.validates`` decorator for defining field validators as Schema methods ([ref]). Thanks [ref].
- Performance improvements.
- Defining ``__marshallable__`` on complex objects is no longer necessary.
- Add ``fields.Constant``. Thanks [ref].

Deprecation/Removals:

- Remove ``skip_missing`` class Meta option. By default, missing inputs are excluded from serialized output ([ref]).
- Remove optional ``context`` parameter that gets passed to methods for ``Method`` fields.
- ``Schema.validator`` is deprecated. Use ``marshmallow.validates_schema`` instead.
- ``utils.get_func_name`` is removed. Use ``utils.get_callable_name`` instead.

Bug fixes:

- Fix serializing values from keyed tuple types (regression of [ref]). Thanks [ref] for reporting.

Other changes:

- Remove unnecessary call to ``utils.get_value`` for ``Function`` and ``Method`` fields ([ref]). Thanks [ref].
- Serializing a collection without passing ``many=True`` will not result in an error. Be very careful to pass the ``many`` argument when necessary.

Support:

- Documentation: Update Flask and Peewee examples. Update Quickstart.

Changes from 2.0.0b2:

- ``Boolean`` field serializes ``None`` to ``None``, for consistency with other fields ([ref]). Thanks [ref] for reporting.
- Bug fix: ``load_only`` fields do not get validated during serialization.
- Implicit passing of original, raw data to Schema validators is removed. Use ``@marshmallow.validates_schema(pass_original=True)`` instead.

2.0.0b2 (2015-05-03)
++++++++++++++++++++

Features:

- Add useful ``__repr__`` methods to validators ([ref]). Thanks [ref].
- *Backwards-incompatible*: By default, ``NaN``, ``Infinity``, and ``-Infinity`` are invalid values for ``fields.Decimal``. Pass ``allow_nan=True`` to allow these values. Thanks [ref].

Changes from 2.0.0b1:

- Fix serialization of ``None`` for `Time`, `TimeDelta`, and `Date` fields (a regression introduced in 2.0.0a1).

Includes bug fixes from 1.2.6.

2.0.0b1 (2015-04-26)
++++++++++++++++++++

Features:

- Errored fields will not appear in (de)serialized output dictionaries ([ref], [ref]).
- Instantiate ``OPTIONS_CLASS`` in ``SchemaMeta``. This makes ``Schema.opts`` available in metaclass methods. It also causes validation to occur earlier (upon ``Schema`` class declaration rather than instantiation).
- Add ``SchemaMeta.get_declared_fields`` class method to support adding additional declared fields.

Deprecation/Removals:

- Remove ``allow_null`` parameter of ``fields.Nested`` ([ref]).

Changes from 2.0.0a1:

- Fix serialization of `None` for ``fields.Email``.

2.0.0a1 (2015-04-25)
++++++++++++++++++++

Features:

- *Backwards-incompatible*: When ``many=True``, the errors dictionary returned by ``dump`` and ``load`` will be keyed on the indices of invalid items in the (de)serialized collection ([ref]). Add ``index_errors=False`` on a Schema's ``class Meta`` options to disable this behavior.
- *Backwards-incompatible*: By default, fields will raise a ValidationError if the input is ``None``. The ``allow_none`` parameter can override this behavior.
- *Backwards-incompatible*: A ``Field's`` ``default`` parameter is only used if explicitly set and the field's value is missing in the input to `Schema.dump`. If not set, the key will not be present in the serialized output for missing values . This is the behavior for *all* fields. ``fields.Str`` no longer defaults to ``''``, ``fields.Int`` no longer defaults to ``0``, etc. ([ref]). Thanks [ref] for the feedback.
- In ``strict`` mode, a ``ValidationError`` is raised. Error messages are accessed via the ``ValidationError's`` ``messages`` attribute ([ref]).
- Add ``allow_none`` parameter to ``fields.Field``. If ``False`` (the default), validation fails when the field's value is ``None`` ([ref], [ref]). If ``allow_none`` is ``True``, ``None`` is considered valid and will deserialize to ``None``.
- Schema-level validators can store error messages for multiple fields ([ref]). Thanks [ref] for the suggestion.
- Add ``pre_load``, ``post_load``, ``pre_dump``, and ``post_dump`` Schema method decorators for defining pre- and post- processing routines ([ref], [ref]). Thanks [ref], [ref], and [ref] for the suggestions and feedback. Thanks [ref] for the implementation.
- Error message for ``required`` validation is configurable. ([ref]). Thanks [ref] for the suggestion. Thanks [ref] for the implementation.
- Add ``load_from`` parameter to fields ([ref]). Thanks [ref].
- Add ``load_only`` and ``dump_only`` parameters to fields ([ref], [ref]). Thanks [ref].
- Add `missing` parameter to fields ([ref]). Thanks [ref].
- Schema validators can take an optional ``raw_data`` argument which contains raw input data, incl. data not specified in the schema ([ref]). Thanks [ref].
- Add ``validate.OneOf`` ([ref]) and ``validate.ContainsOnly`` ([ref]) validators. Thanks [ref].
- Error messages for validators can be interpolated with `{input}` and other values (depending on the validator).
- ``fields.TimeDelta`` always serializes to an integer value in order to avoid rounding errors ([ref]). Thanks [ref].
- Add ``include`` class Meta option to support field names which are Python keywords ([ref]). Thanks [ref] for the suggestion.
- ``exclude`` parameter is respected when used together with ``only`` parameter ([ref]). Thanks [ref] for the catch and patch.
- ``fields.List`` works as expected with generators and sets ([ref]). Thanks [ref].

Deprecation/Removals:

- ``MarshallingError`` and ``UnmarshallingError`` error are deprecated in favor of a single ``ValidationError`` ([ref]).
- ``context`` argument passed to Method fields is deprecated. Use ``self.context`` instead ([ref]).
- Remove ``ForcedError``.
- Remove support for generator functions that yield validators ([ref]). Plain generators of validators are still supported.
- The ``Select/Enum`` field is deprecated in favor of using `validate.OneOf` validator ([ref]).
- Remove legacy, pre-1.0 API (``Schema.data`` and ``Schema.errors`` properties) ([ref]).
- Remove ``null`` value.

Other changes:

- ``Marshaller``, ``Unmarshaller`` were moved to ``marshmallow.marshalling``. These should be considered private API ([ref]).
- Make ``allow_null=True`` the default for ``Nested`` fields. This will make ``None`` serialize to ``None`` rather than a dictionary with empty values ([ref]). Thanks [ref] for the suggestion.

1.2.6 (2015-05-03)
++++++++++++++++++

Bug fixes:

- Fix validation error message for ``fields.Decimal``.
- Allow error message for ``fields.Boolean`` to be customized with the ``error`` parameter (like other fields).

1.2.5 (2015-04-25)
++++++++++++++++++

Bug fixes:

- Fix validation of invalid types passed to a ``Nested`` field when ``many=True`` ([ref]). Thanks [ref] for reporting.

Support:

- Fix pep8 dev dependency for flake8. Thanks [ref].

1.2.4 (2015-03-22)
++++++++++++++++++

Bug fixes:

- Fix behavior of ``as_string`` on ``fields.Integer`` ([ref]). Thanks [ref] for the catch and patch.

Other changes:

- Remove dead code from ``fields.Field``. Thanks [ref].

Support:

- Correction to ``_postprocess`` method in docs. Thanks again [ref].

1.2.3 (2015-03-15)
++++++++++++++++++

Bug fixes:

- Fix inheritance of ``ordered`` class Meta option ([ref]). Thanks [ref] for reporting.

1.2.2 (2015-02-23)
++++++++++++++++++

Bug fixes:

- Fix behavior of ``skip_missing`` and ``accessor`` options when ``many=True`` ([ref]). Thanks [ref].
- Fix bug that could cause an ``AttributeError`` when nesting schemas with schema-level validators ([ref]). Thanks [ref] for reporting.

1.2.1 (2015-01-11)
++++++++++++++++++

Bug fixes:

- A ``Schema's`` ``error_handler``--if defined--will execute if ``Schema.validate`` returns validation errors ([ref]).
- Deserializing `None` returns `None` rather than raising an ``AttributeError`` ([ref]). Thanks [ref] for the catch and patch.

1.2.0 (2014-12-22)
++++++++++++++++++

Features:

- Add ``QuerySelect`` and ``QuerySelectList`` fields ([ref]).
- Convert validators in ``marshmallow.validate`` into class-based callables to make them easier to use when declaring fields ([ref]).
- Add ``Decimal`` field which is safe to use when dealing with precise numbers ([ref]).

Thanks [ref] for these contributions.

Bug fixes:

- ``Date`` fields correctly deserializes to a ``datetime.date`` object when ``python-dateutil`` is not installed ([ref]). Thanks [ref] for the catch and patch.
- Fix bug that raised an ``AttributeError`` when using a class-based validator.
- Fix ``as_string`` behavior of Number fields when serializing to default value.
- Deserializing ``None`` or the empty string with either a ``DateTime``, ``Date``, ``Time`` or ``TimeDelta`` results in the correct unmarshalling errors ([ref]). Thanks [ref] for reporting and helping with this.
- Fix error handling when deserializing invalid UUIDs ([ref]). Thanks [ref] for the catch and patch.
- ``Schema.loads`` correctly defaults to use the value of ``self.many`` rather than defaulting to ``False`` ([ref]). Thanks [ref] for the catch and patch.
- Validators, data handlers, and preprocessors are no longer shared between schema subclasses ([ref]). Thanks [ref] for reporting.
- Fix error handling when passing a ``dict`` or ``list`` to a ``ValidationError`` ([ref]). Thanks [ref] for reporting.

Deprecation:

- The validator functions in the ``validate`` module are deprecated in favor of the class-based validators ([ref]).
- The ``Arbitrary``, ``Price``, and ``Fixed`` fields are deprecated in favor of the ``Decimal`` field ([ref]).

Support:

- Update docs theme.
- Update contributing docs ([ref]).
- Fix namespacing example in "Extending Schema" docs. Thanks [ref].
- Exclude virtualenv directories from syntax checking ([ref]). Thanks [ref].


1.1.0 (2014-12-02)
++++++++++++++++++

Features:

- Add ``Schema.validate`` method which validates input data against a schema. Similar to ``Schema.load``, but does not call ``make_object`` and only returns the errors dictionary.
- Add several validation functions to the ``validate`` module. Thanks [ref].
- Store field name and instance on exceptions raised in ``strict`` mode.

Bug fixes:

- Fix serializing dictionaries when field names are methods of ``dict`` (e.g. ``"items"``). Thanks [ref] for reporting.
- If a Nested field is passed ``many=True``, ``None`` serializes to an empty list. Thanks [ref] for reporting.
- Fix behavior of ``many`` argument passed to ``dump`` and ``load``. Thanks [ref] for reporting and helping with this.
- Fix ``skip_missing`` behavior for ``String`` and ``List`` fields. Thanks [ref] for reporting.
- Fix compatibility with python-dateutil 2.3.
- More consistent error messages across DateTime, TimeDelta, Date, and Time fields.

Support:

- Update Flask and Peewee examples.

1.0.1 (2014-11-18)
++++++++++++++++++

Hotfix release.

- Ensure that errors dictionary is correctly cleared on each call to Schema.dump and Schema.load.

1.0.0 (2014-11-16)
++++++++++++++++++

Adds new features, speed improvements, better error handling, and updated documentation.

- Add ``skip_missing`` ``class Meta`` option.
- A field's ``default`` may be a callable.
- Allow accessor function to be configured via the ``Schema.accessor`` decorator or the ``__accessor__`` class member.
- ``URL`` and ``Email`` fields are validated upon serialization.
- ``dump`` and ``load`` can receive the ``many`` argument.
- Move a number of utility functions from fields.py to utils.py.
- More useful ``repr`` for ``Field`` classes.
- If a field's default is ``fields.missing`` and its serialized value is ``None``, it will not be included in the final serialized result.
- Schema.dumps no longer coerces its result to a binary string on Python 3.
- *Backwards-incompatible*: Schema output is no longer an ``OrderedDict`` by default. If you want ordered field output, you must explicitly set the ``ordered`` option to ``True``.
- *Backwards-incompatible*: `error` parameter of the `Field` constructor is deprecated. Raise a `ValidationError` instead.
- Expanded test coverage.
- Updated docs.

1.0.0-a (2014-10-19)
++++++++++++++++++++

Major reworking and simplification of the public API, centered around support for deserialization, improved validation, and a less stateful ``Schema`` class.

* Rename ``Serializer`` to ``Schema``.
* Support for deserialization.
* Use the ``Schema.dump`` and ``Schema.load`` methods for serializing and deserializing, respectively.
* *Backwards-incompatible*: Remove ``Serializer.json`` and ``Serializer.to_json``. Use ``Schema.dumps`` instead.
* Reworked fields interface.
* *Backwards-incompatible*: ``Field`` classes implement ``_serialize`` and ``_deserialize`` methods. ``serialize`` and ``deserialize`` comprise the public API for a ``Field``. ``Field.format`` and ``Field.output`` have been removed.
* Add ``exceptions.ForcedError`` which allows errors to be raised during serialization (instead of storing errors in the ``errors`` dict).
* *Backwards-incompatible*: ``DateTime`` field serializes to ISO8601 format by default (instead of RFC822).
* *Backwards-incompatible*: Remove ``Serializer.factory`` method. It is no longer necessary with the ``dump`` method.
* *Backwards-incompatible*: Allow nesting a serializer within itself recursively. Use ``exclude`` or ``only`` to prevent infinite recursion.
* *Backwards-incompatible*: Multiple errors can be stored for a single field. The errors dictionary returned by ``load`` and ``dump`` have lists of error messages keyed by field name.
* Remove ``validated`` decorator. Validation occurs within ``Field`` methods.
* ``Function`` field raises a ``ValueError`` if an uncallable object is passed to its constructor.
* ``Nested`` fields inherit context from their parent.
* Add ``Schema.preprocessor`` and ``Schema.validator`` decorators for registering preprocessing and schema-level validation functions respectively.
* Custom error messages can be specified by raising a ``ValidationError`` within a validation function.
* Extra keyword arguments passed to a Field are stored as metadata.
* Fix ordering of field output.
* Fix behavior of the ``required`` parameter on ``Nested`` fields.
* Fix serializing keyed tuple types (e.g. ``namedtuple``) with ``class Meta`` options.
* Fix default value for ``Fixed`` and ``Price`` fields.
* Fix serialization of binary strings.
* ``Schemas`` can inherit fields from non-``Schema`` base classes (e.g. mixins). Also, fields are inherited according to the MRO (rather than recursing over base classes). Thanks [ref].
* Add ``Str``, ``Bool``, and ``Int`` field class aliases.

0.7.0 (2014-06-22)
++++++++++++++++++

* Add ``Serializer.error_handler`` decorator that registers a custom error handler.
* Add ``Serializer.data_handler`` decorator that registers data post-processing callbacks.
* *Backwards-incompatible*: ``process_data`` method is deprecated. Use the ``data_handler`` decorator instead.
* Fix bug that raised error when passing ``extra`` data together with ``many=True``. Thanks [ref] for reporting.
* If ``required=True`` validation is violated for a given ``Field``, it will raise an error message that is different from the message specified by the ``error`` argument. Thanks [ref].
* More generic error message raised when required field is missing.
* ``validated`` decorator should only wrap a ``Field`` class's ``output`` method.

0.6.0 (2014-06-03)
++++++++++++++++++

* Fix bug in serializing keyed tuple types, e.g. ``namedtuple`` and ``KeyedTuple``.
* Nested field can load a serializer by its class name as a string. This makes it easier to implement 2-way nesting.
* Make Serializer.data override-able.

0.5.5 (2014-05-02)
++++++++++++++++++

* Add ``Serializer.factory`` for creating a factory function that returns a Serializer instance.
* ``MarshallingError`` stores its underlying exception as an instance variable. This is useful for inspecting errors.
* ``fields.Select`` is aliased to ``fields.Enum``.
* Add ``fields.__all__`` and ``marshmallow.__all__`` so that the modules can be more easily extended.
* Expose ``Serializer.OPTIONS_CLASS`` as a class variable so that options defaults can be overridden.
* Add ``Serializer.process_data`` hook that allows subclasses to manipulate the final output data.

0.5.4 (2014-04-17)
++++++++++++++++++

* Add ``json_module`` class Meta option.
* Add ``required`` option to fields . Thanks [ref].
* Tested on Python 3.4 and PyPy.

0.5.3 (2014-03-02)
++++++++++++++++++

* Fix ``Integer`` field default. It is now ``0`` instead of ``0.0``. Thanks [ref].
* Add ``context`` param to ``Serializer``. Allows accessing arbitrary objects in ``Function`` and ``Method`` fields.
* ``Function`` and ``Method`` fields raise ``MarshallingError`` if their argument is uncallable.


0.5.2 (2014-02-10)
++++++++++++++++++

* Enable custom field validation via the ``validate`` parameter.
* Add ``utils.from_rfc`` for parsing RFC datestring to Python datetime object.

0.5.1 (2014-02-02)
++++++++++++++++++

* Avoid unnecessary attribute access in ``utils.to_marshallable_type`` for improved performance.
* Fix RFC822 formatting for localized datetimes.

0.5.0 (2013-12-29)
++++++++++++++++++

* Can customize validation error messages by passing the ``error`` parameter to a field.
* *Backwards-incompatible*: Rename ``fields.NumberField`` -> ``fields.Number``.
* Add ``fields.Select``. Thanks [ref].
* Support nesting a Serializer within itself by passing ``"self"`` into ``fields.Nested`` (only up to depth=1).
* *Backwards-incompatible*: No implicit serializing of collections. Must set ``many=True`` if serializing to a list. This ensures that marshmallow handles singular objects correctly, even if they are iterable.
* If Nested field ``only`` parameter is a field name, only return a single value for the nested object (instead of a dict) or a flat list of values.
* Improved performance and stability.

0.4.1 (2013-12-01)
++++++++++++++++++

* An object's ``__marshallable__`` method, if defined, takes precedence over ``__getitem__``.
* Generator expressions can be passed to a serializer.
* Better support for serializing list-like collections (e.g. ORM querysets).
* Other minor bugfixes.

0.4.0 (2013-11-24)
++++++++++++++++++

* Add ``additional`` `class Meta` option.
* Add ``dateformat`` `class Meta` option.
* Support for serializing UUID, date, time, and timedelta objects.
* Remove ``Serializer.to_data`` method. Just use ``Serialize.data`` property.
* String field defaults to empty string instead of ``None``.
* *Backwards-incompatible*: ``isoformat`` and ``rfcformat`` functions moved to utils.py.
* *Backwards-incompatible*: Validation functions moved to validate.py.
* *Backwards-incompatible*: Remove types.py.
* Reorder parameters to ``DateTime`` field (first parameter is dateformat).
* Ensure that ``to_json`` returns bytestrings.
* Fix bug with including an object property in ``fields`` Meta option.
* Fix bug with passing ``None`` to a serializer.

0.3.1 (2013-11-16)
++++++++++++++++++

* Fix bug with serializing dictionaries.
* Fix error raised when serializing empty list.
* Add ``only`` and ``exclude`` parameters to Serializer constructor.
* Add ``strict`` parameter and option: causes Serializer to raise an error if invalid data are passed in, rather than storing errors.
* Updated Flask + SQLA example in docs.

0.3.0 (2013-11-14)
++++++++++++++++++

* Declaring Serializers just got easier. The *class Meta* paradigm allows you to specify fields more concisely. Can specify ``fields`` and ``exclude`` options.
* Allow date formats to be changed by passing ``format`` parameter to ``DateTime`` field constructor. Can either be ``"rfc"`` (default), ``"iso"``, or a date format string.
* More useful error message when declaring fields as classes (instead of an instance, which is the correct usage).
* Rename MarshallingException -> MarshallingError.
* Rename marshmallow.core -> marshmallow.serializer.

0.2.1 (2013-11-12)
++++++++++++++++++

* Allow prefixing field names.
* Fix storing errors on Nested Serializers.
* Python 2.6 support.

0.2.0 (2013-11-11)
++++++++++++++++++

* Field-level validation.
* Add ``fields.Method``.
* Add ``fields.Function``.
* Allow binding of extra data to a serialized object by passing the ``extra`` param when initializing a ``Serializer``.
* Add ``relative`` paramater to ``fields.Url`` that allows for relative URLs.

0.1.0 (2013-11-10)
++++++++++++++++++

* First release.
