### 4.2.0 (Next)

#### Features

* [[ref]]([ref]): Add `API.eager_load!` to compile an API and load its I18n translations at boot - a contributor.
* [[ref]]([ref]): Compile the APIs mounted in a Rails application's routes at boot when it eager loads - a contributor.
* [[ref]]([ref]): Add `Grape::ErrorFormatter::ProblemJson` to answer errors as RFC 9457 problem details - a contributor.
* [[ref]]([ref]): Add `Grape.config.allow_undeclared_params`, answering 400 to undeclared params when `false`, the Grape 5.0 default - a contributor.
* [[ref]]([ref]): Drop support for Rails 7.2 and require ActiveSupport 8.0 - a contributor.
* [[ref]]([ref]): Use the reusable Danger workflow with a separate Gemfile - a contributor.
* [[ref]]([ref]): Drop support for Rack 2.2 and 3.0 and require Rack 3.1 - a contributor.
* [[ref]]([ref]): Add benchmarks that fail a pull request that makes Grape slower or allocate more, with [Duel](https://github.com/sferik/duel-ruby) - a contributor.
* [[ref]]([ref]): Report `endpoint_call.grape` around an endpoint's whole stack, with the response the client gets - a contributor.
* [[ref]]([ref]): Pin workflow actions to commits and grant their tokens only what they need - a contributor.
* [[ref]]([ref]): Call Danger's workflows from danger/danger-pr-comment, where they moved - a contributor.
* [[ref]]([ref]): Skip posting empty Danger report comments - a contributor.
* [[ref]]([ref]): Freeze Grape's constants all the way down - a contributor.
* [[ref]]([ref]): Define Grape's callable constants as modules rather than lambdas - a contributor.
* [[ref]]([ref]): Build param defaults and custom type coercions from frozen objects rather than procs - a contributor.
* [[ref]]([ref]): Look up the header versioner's vendor pattern once, when it is built - a contributor.
* [[ref]]([ref]): Run the test workflow on pushes to master only, not twice for a pull request's branch - a contributor.
* [[ref]]([ref]): Run the Duel benchmarks under ZJIT as well as YJIT - a contributor.
* Your contribution here.

#### Fixes

* [[ref]]([ref]): Speed up group validators inside large Array scopes by only inspecting declared attrs - a contributor.
* [[ref]]([ref]): Answer 404 when every route on a path cascades, however many there are - a contributor.
* [[ref]]([ref]): Pin `git` below 6 so Danger can load - a contributor.
* [[ref]]([ref]): Fix file uploads rejected inside `oneof` variants - a contributor.
* [[ref]]([ref]): Split the router's miss and cascade paths and name its methods for what they do - a contributor.
* [[ref]]([ref]): Update rubocop to 1.92.2 and tighten Metrics and line length limits - a contributor.
* [[ref]]([ref]): Clear the RuboCop todo and remove `.rubocop_todo.yml` - a contributor.
* [[ref]]([ref]): Remove the unused `ParamsScope#root?` and cover the placeholder skip in `validate_elements!` - a contributor.
* [[ref]]([ref]): Look up the validation error format once per response instead of once per message - a contributor.
* [[ref]]([ref]): Stop a 405 behind `Rack::Cascade` from making the next app answer 405 too - a contributor.
* [[ref]]([ref]): Declare `rexml` in the test bundle instead of relying on Danger to bring it in - a contributor.
* [[ref]]([ref]): Raise `ArgumentError` on a `version` that is not a String, Symbol or Integer, such as a positional options Hash - a contributor.
* [[ref]]([ref]): Make a helper reach the routes declared above it in its scope - a contributor.
* [[ref]]([ref]): Cascade past a mounted Rack app that declines with a lowercase `x-cascade` - a contributor.
* [[ref]]([ref]): Answer a route opening with an optional segment without it under a namespace, prefix or mount path - a contributor.
* [[ref]]([ref]): Honour `given` and empty optional Hash scopes in group validators - a contributor.
* [[ref]]([ref]): Stop a `given` in an Array from passing over elements sent empty - a contributor.
* [[ref]]([ref]): Name the element a request sent in errors from a scope under a `given` in an Array - a contributor.
* [[ref]]([ref]): Find params declared with String names under `build_with :hash` - a contributor.
* [[ref]]([ref]): Speed up auto-`OPTIONS`, 405 and 404 answers on APIs with many paths - a contributor.
* [[ref]]([ref]): Skip the query parse when building the params of a request with no query string - a contributor.
* [[ref]]([ref]): Answer the `Accept` lists axios, jQuery and HTTPie send without negotiating them on every request - a contributor.
* [[ref]]([ref]): Let a `rescue_from :all` in a namespace or mounted API outrank the enclosing scope's handlers - a contributor.
* [[ref]]([ref]): Speed up `declared` by working out each param's key and empty value when the endpoint compiles - a contributor.
* [[ref]]([ref]): Validate the params of an optional Hash scope without the attributes iterator - a contributor.
* [[ref]]([ref]): Skip the query merge when building the params of a body sent without a query string - a contributor.
* [[ref]]([ref]): Fix two dead links in the README - a contributor.
* [[ref]]([ref]): Drop the `active_support/isolated_execution_state` require that ActiveSupport now autoloads - a contributor.
* [[ref]]([ref]): Stop reporting the keys of a param its validators rejected as undeclared - a contributor.
* [[ref]]([ref]): Apply a mounting API's `default_error_status` to routes defined before the mount - a contributor.
* [[ref]]([ref]): Close and delete multipart upload tempfiles once the response is closed - a contributor, a contributor.
* [[ref]]([ref]): Let a mounted API `use` the named params of the scope it is mounted in - a contributor.
* [[ref]]([ref]): Move the endpoint Rack stack building into `Endpoint::RackStack` to fix RuboCop - a contributor.
* [[ref]]([ref]): Report a nested Array scope that got no Array under its own name only - a contributor.
* [[ref]]([ref]): Report a required param the request left out as missing only - a contributor.
* [[ref]]([ref]): Stop reading a setting by its key on an API class, such as `MyAPI.namespace_setting(:key)`, from being recorded and discarding the compiled API - a contributor.
* [[ref]]([ref]): Make `use`, `http_basic`, callbacks and `rescue_from` reach every route of their scope, including those declared above them - a contributor.
* [[ref]]([ref]): Keep a namespace to the `version`, `format`, `prefix` and other settings declared above it - a contributor.
* [[ref]]([ref]): Raise `ArgumentError` when a `values` Proc needs more than one argument - a contributor.
* [[ref]]([ref]): Keep what a mounted API's superclass declares, such as its helpers, callbacks and `prefix` - a contributor.
* Your contribution here.

### 4.1.0 (2026-10-31)

#### Features

* [[ref]]([ref]): Bench 4.0.0 in the version throughput benchmark - a contributor.
* [[ref]]([ref]): Bench ZJIT alongside YJIT in the version benchmark - a contributor.
* [[ref]]([ref]): Bench static, parameterized and many-route shapes in separate tables in the version throughput benchmark - a contributor.
* [[ref]]([ref]): Re-bench only `master` in the version throughput benchmark and carry released versions' results over - a contributor.
* [[ref]]([ref]): Lint every response of an API once under `lint!`, including the router's 404 and mounted Rack apps, instead of inside each endpoint's stack - a contributor.
* [[ref]]([ref]): Require Ruby 3.3.1, the first 3.3 release that parses anonymous argument forwarding from inside a block - a contributor.
* [[ref]]([ref]): Add the grape-on-rack app as a live-server memory profiling harness - a contributor.
* [[ref]]([ref]): Add `:md` and `:markdown` formatters that render an object's `to_markdown`, for APIs that declare a `text/markdown` content type - a contributor.
* [[ref]]([ref]): Add a built-in `:jsonl` (JSON Lines) format that streams an Enumerator body - a contributor.
* [[ref]]([ref]): Add the `raise_rescue_handler_errors` setting to let an exception raised inside a `rescue_from` block propagate - a contributor.

#### Fixes

* [[ref]]([ref]): Pin `json` below 3 in the gemfiles whose dependencies cannot use it - a contributor.
* [[ref]]([ref]): Update rubocop to 1.90.0 and rubocop-performance to 1.27.0 - a contributor.
* [[ref]]([ref]): Skip the dry-types round trip when a value already is the declared type - a contributor.
* [[ref]]([ref]): Read path captures out of the router's union match instead of re-running the route's pattern - a contributor.
* [[ref]]([ref]): Pin the router's request-time isolation regressions through requests instead of its instance variables - a contributor.
* [[ref]]([ref]): Return the elements of an Array params scope that are not a Hash from `declared` instead of raising - a contributor.
* [[ref]]([ref]): Forward the class methods kept off an API class to its base instance explicitly, and pin what `delegate_missing_to` still answers - a contributor.
* [[ref]]([ref]): Speed up header versioning, content negotiation, params validation and error responses on the request path - a contributor.
* [[ref]]([ref]): Correct code comments that no longer match the code - a contributor.
* [[ref]]([ref]): Speed up error responses, param defaults and deciding whether to read a request body - a contributor.
* [[ref]]([ref]): Speed up matching fully static routes - a contributor.
* [[ref]]([ref]): Route a path carrying raw non-ASCII bytes on an API with a non-ASCII route instead of raising `Encoding::CompatibilityError` - a contributor.
* [[ref]]([ref]): Look for a 405 neighbour only on paths the request's method has no route on - a contributor.
* [[ref]]([ref]): Speed up matching among many parameterized routes - a contributor.
* [[ref]]([ref]): Speed up path-versioned requests and error responses - a contributor.
* [[ref]]([ref]): Present an error response with the entity a `desc` `failure:` keyword names - a contributor.
* [[ref]]([ref]): Speed up `declared` filling in a missing Hash param - a contributor.
* [[ref]]([ref]): Read a configuration key nested in a Hash or an Array in a remountable API instead of raising `NoMethodError` - a contributor.
* [[ref]]([ref]): Route a path running on from the segment ahead of a trailing `*path` the same way on an API with many routes as on one with few - a contributor.
* [[ref]]([ref]): Answer a `DELETE` whose body holds bytes invalid in its encoding with `200` instead of raising `ArgumentError` - a contributor.
* [[ref]]([ref]): Keep every mount of an API mounted more than once when a later declaration refreshes the mounts - a contributor.
* [[ref]]([ref]): Answer a `HEAD` request for a path no route matches without a body - a contributor.
* [[ref]]([ref]): Answer an `error!` String message with its own status instead of a `500` when the route names a `failure` entity for that status - a contributor.
* [[ref]]([ref]): Reject a value that is not an Array, and a member of none of the types, in a collection with multiple member types instead of passing them on as `nil` and `InvalidValue` - a contributor.
* [[ref]]([ref]): Reject an element that is not a Hash in an Array param given a block, and stop `declared` raising on a value that is not a Hash where nested params are declared - a contributor.
* [[ref]]([ref]): Send a content type for an `api_format` the API does not declare instead of a `nil` header - a contributor.
* [[ref]]([ref]): Correct the README on where `using: :param` reads the version from and on the status of an unsupported request content type - a contributor.
* [[ref]]([ref]): Stop reading a setting on an API class, such as `MyAPI.version`, from discarding the compiled API and re-mounting everything mounted in it - a contributor.
* [[ref]]([ref]): Stop keeping every instance a mounted API was re-mounted with each time a later declaration refreshed the mounts - a contributor.
* [[ref]]([ref]): Correct two README examples whose shown response did not match their request - a contributor.
* [[ref]]([ref]): Hand a Proc passed as the last argument to `use`, `insert_before` or `insert_after` to the middleware instead of taking it for its block - a contributor.
* [[ref]]([ref]): Label a `redirect` body the caller supplies with the API format it is rendered in instead of `text/plain` - a contributor.
* [[ref]]([ref]): Stop the request path resolving params it was not asked for - a contributor.
* [[ref]]([ref]): Stop allocating two match caches per route that Mustermann is never asked to use - a contributor.
* [[ref]]([ref]): Stop copying the query params of a request whose params builder builds a new object - a contributor.
* [[ref]]([ref]): Run every endpoint's Rack stack through one shared lambda instead of one allocated per endpoint, and make `Grape::Endpoint#run` public - a contributor.
* [[ref]]([ref]): Hold a static `values` or `except_values` collection as it came instead of behind a lambda that only hands it back - a contributor.
* [[ref]]([ref]): Replace a registry on registration instead of writing into it, so a registered formatter, parser, params builder, validator or versioner cannot be changed underneath a reader - a contributor.
* [[ref]]([ref]): Check `Boolean` values directly instead of through `Grape::API::Boolean.build` - a contributor.
* [[ref]]([ref]): Match a header-versioned vendor declared with capitals - a contributor.
* [[ref]]([ref]): Match a header version or content type declared with capitals - a contributor.
* [[ref]]([ref]): Drop the routed-version check left behind in `Versioner::Path#before` - a contributor.
* [[ref]]([ref]): Leave the API format untouched when `format` rejects one with no content type - a contributor.
* [[ref]]([ref]): Name a nested array element by its own indices when a Hash scope sits between two Array scopes - a contributor.
* [[ref]]([ref]): Require exactly one name for a `requires` or `optional` block - a contributor.
* [[ref]]([ref]): Accept a beginless range of `values` for a bare `Array` type - a contributor.
* [[ref]]([ref]): Say a param is invalid when its validation error has no message, instead of naming the exception class - a contributor.
* [[ref]]([ref]): Honour the message of a `coerce:` option given as `{ value:, message: }` - a contributor.
* [[ref]]([ref]): Merge a middleware's headers with a guard clause instead of a `case` - a contributor.
* [[ref]]([ref]): Cover the header versioner's last two branches - a contributor.
* [[ref]]([ref]): Cover the router's missed branches and drop its dead guards - a contributor.
* [[ref]]([ref]): Drop the unused `simplecov-lcov` setup; Coveralls reads SimpleCov's own results - a contributor.
* [[ref]]([ref]): Drop the safe navigation on the declared handler's contract key maps - a contributor.
* [[ref]]([ref]): Render an XML error without checking for `to_xml` - a contributor.
* [[ref]]([ref]): Stop copying the formatter and calling empty filter phases per request - a contributor.
* [[ref]]([ref]): Load rails before grape in the Rails gemfiles so the specs exercise loading `Grape::Railtie` - a contributor.
* [[ref]]([ref]): Answer params and versions holding invalid bytes instead of raising `ArgumentError` - a contributor.
* [[ref]]([ref]): Reserve `blank?` and `present?` for outside input and check Grape's own values precisely - a contributor.
* [[ref]]([ref]): Fold `SingleAttributeIterator` and `MultipleAttributesIterator` into `AttributesIterator` - a contributor.
* [[ref]]([ref]): Reject `nil` for a required param with `values` in a nested scope, as the root scope does - a contributor.
* [[ref]]([ref]): Reject a number with a fractional part for an `Integer` param instead of truncating it - a contributor.
* [[ref]]([ref]): Route a mounted Rack app as an ANY route in the order it was mounted - a contributor.
* [[ref]]([ref]): Read a header version holding a hyphen, such as `2024-06-20`, whole - a contributor.
* [[ref]]([ref]): Validate a blank element of an optional Array block when other elements are not blank - a contributor.
* [[ref]]([ref]): Answer in the default format when a negotiated format cannot render the body, instead of 500 - a contributor.
* [[ref]]([ref]): Stop copying the error middleware on requests that do not fail - a contributor.
* [[ref]]([ref]): Stop copying the header versioner per request for an Accept header it answers from its table - a contributor.
* [[ref]]([ref]): Stop copying the auth middleware per request - a contributor.
* [[ref]]([ref]): Raise from `error!` instead of throwing `:error`, so a transaction it leaves rolls back - a contributor.
* [[ref]]([ref]): Keep a logger set on one API from replacing every other API's - a contributor.
* [[ref]]([ref]): Answer `cascade` false from the reader for a version declared with `cascade: false` - a contributor.
* [[ref]]([ref]): Scrub outside input through one helper, `Grape::Util::Scrub` - a contributor.
* [[ref]]([ref]): Resolve a scope's request params in `ParamsScope` instead of the params DSL - a contributor.
* [[ref]]([ref]): Restore the Error middleware's two defaults without restating every option - a contributor.
* [[ref]]([ref]): Define `requires` and `optional` from one definition - a contributor.
* [[ref]]([ref]): Hold every method to RuboCop's default cyclomatic complexity - a contributor.
* [[ref]]([ref]): Hold every method to RuboCop's default perceived complexity - a contributor.
* [[ref]]([ref]): Allocate less per request when presenting an entity or reading path params - a contributor.
* [[ref]]([ref]): Shrink each request's copy of its endpoint - a contributor.
* [[ref]]([ref]): Hold every method to RuboCop's default ABC size - a contributor.
* [[ref]]([ref]): Hold every module to RuboCop's default length - a contributor.
* [[ref]]([ref]): Define `InheritableSetting`'s scalar settings and scope flags by key - a contributor.
* [[ref]]([ref]): Keep each API's content type order when negotiating a browser's `*/*` - a contributor.
* [[ref]]([ref]): Answer `HEAD` without a body from a mounted Rack app by wrapping the router in `Rack::Head` - a contributor.

### 4.0.1 (2026-09-15)

#### Fixes

* [[ref]]([ref]): Stop reading a class-level setting on an API with nested mounts from remounting the whole mount tree - a contributor.

### 4.0.0 (2026-09-07)

#### Features

* [[ref]]([ref]): Remove Guard - a contributor.
* [[ref]]([ref]): Make `forward_match` an internal kwarg instead of a route option - a contributor.
* [[ref]]([ref]): Pass `http_methods` to `Grape::Endpoint` as a keyword instead of via options - a contributor.
* [[ref]]([ref]): Pass `path` to `Grape::Endpoint` as a keyword instead of via options - a contributor.
* [[ref]]([ref]): Add `Grape::Endpoint#mounted_app` reader and `app:` keyword - a contributor.
* [[ref]]([ref]): Rename `Grape::Endpoint`'s `for:` keyword to `api:` and expose `#api` - a contributor.
* [[ref]]([ref]): Promote route metadata (`version`, `namespace`, `prefix`, `requirements`, `anchor`, `settings`) to `Grape::Router::Route` keyword arguments, and drop the unused `Grape::Endpoint::Options` `format` member - a contributor.
* [[ref]]([ref]): Remove the dead `format` keyword from `Grape::Router::Pattern` - a contributor.
* [[ref]]([ref]): Read a route's `version`, `anchor` and `requirements` from its pattern instead of storing them again on the route - a contributor.
* [[ref]]([ref]): Move HEAD route creation into `Grape::Router::Route#to_head` - a contributor.
* [[ref]]([ref]): Stop populating the write-only `namespace_setting(:description)` in `desc` - a contributor.
* [[ref]]([ref]): Make `Grape::Util::InheritableSetting#namespace_reverse_stackable` internal, exposing `rescue_handlers` / `base_only_rescue_handlers` / `add_rescue_handlers` instead - a contributor.
* [[ref]]([ref]): Add a `Grape::Mountable` marker to identify a Grape app instead of duck-typing on `respond_to?(:inheritable_setting)` - a contributor.
* [[ref]]([ref]): Move `Grape::Path` to `Grape::Router::Pattern::Path` and add a `Grape::Router::Pattern.build` factory (`Grape::Path` kept as a deprecated constant) - a contributor.
* [[ref]]([ref]): Make route `params` a first-class endpoint input and split `Grape::Router::Route#params` into `#params` (declared definitions) and `#params_for(input)` (extracted values) - a contributor.
* [[ref]]([ref]): Make route `requirements` and `anchor` explicit keyword arguments and first-class endpoint inputs instead of opaque `route_options` keys - a contributor.
* [[ref]]([ref]): Compare the base API instead of `to_s` when refreshing a mounted app - a contributor.
* [[ref]]([ref]): Remove `Grape::Util::ReverseStackableValues`, storing rescue handlers in plain per-scope hashes merged over `InheritableSetting#parent` - a contributor.
* [[ref]]([ref]): Internalize params state (validations, declared params, param documentation, named params) behind `Grape::Util::InheritableSetting` accessors, and remove the unused `api_class` / `point_in_time_copies` readers - a contributor.
* [[ref]]([ref]): Internalize callback filters behind `Grape::Util::InheritableSetting` accessors (`callbacks` / `add_callback`) - a contributor.
* [[ref]]([ref]): Internalize the remaining rescue configuration (`rescue_options`, meta-selector handlers and flags) behind `Grape::Util::InheritableSetting` accessors - a contributor.
* [[ref]]([ref]): Internalize content negotiation state (content types, formatters, parsers, error formatters) behind `Grape::Util::InheritableSetting` accessors - a contributor.
* [[ref]]([ref]): Internalize `represent` registrations behind `Grape::Util::InheritableSetting` accessors (`representations` / `add_representation`), and remove the inert `:representations` seeding in `Grape::Endpoint#initialize` - a contributor.
* [[ref]]([ref]): Internalize middleware and helper registrations behind `Grape::Util::InheritableSetting` accessors (`middleware` / `add_middleware`, `helpers` / `add_helper`) - a contributor.
* [[ref]]([ref]): Internalize namespace and mount-path registrations behind `Grape::Util::InheritableSetting` accessors (`namespaces` / `add_namespace` / `namespace_path` / `namespace_requirements`, `mount_path` / `add_mount_path`) - a contributor.
* [[ref]]([ref]): Internalize contract key maps behind `Grape::Util::InheritableSetting` accessors (`contract_key_maps` / `add_contract_key_map`) - a contributor.
* [[ref]]([ref]): Internalize format and error-response defaults behind `Grape::Util::InheritableSetting` accessors (`format`, `default_format`, `default_error_formatter`, `default_error_status`) - a contributor.
* [[ref]]([ref]): Internalize versioning state behind `Grape::Util::InheritableSetting` accessors (`version`, `version_options`, `root_prefix`, `cascade` / `cascade_defined?`) - a contributor.
* [[ref]]([ref]): Internalize `build_params_with` and `auth` behind `Grape::Util::InheritableSetting` accessors - a contributor.
* [[ref]]([ref]): Internalize routing scope flags behind `Grape::Util::InheritableSetting` accessors (`do_not_route_head`, `do_not_route_options`, `do_not_document`, `lint` — `!` writers / `?` readers), and drop the vestigial `namespace_inheritable` hash copy in `Grape::API::Instance`'s route-config collection - a contributor.
* [[ref]]([ref]): Make `Grape::Util::InheritableSetting`'s raw stores internal where the ecosystem allows: `namespace_inheritable` is now protected and `namespace_stackable_with_hash` private, while `namespace_stackable` stays public for grape-swagger; `Router::Pattern::Path` reads a dedicated `path_settings` snapshot, and `mount_paths` exposes the full mount-path stack - a contributor.
* [[ref]]([ref]): Internalize the route scope behind `Grape::Util::InheritableSetting` accessors (`route_validations`, `route_declared_params`, `route_renamed_params` / `add_route_renamed_param`, `route_description`, `route_settings`, `route_setting`, `inherit_route_params`), so no external code touches the raw `route` store - a contributor.
* [[ref]]([ref]): Move stackable settings storage onto `Grape::Util::InheritableSetting`, resolving inheritance by walking `parent` instead of a second chain; `Grape::Util::StackableValues` becomes a read-only view kept for grape-swagger, and `Grape::Util::BaseInheritable` is removed - a contributor.
* [[ref]]([ref]): Compare `Grape::Util::InheritableSetting` by own state instead of serializing both chains through `to_hash`, and give `Grape::Util::InheritableValues` an `==`, so the duplicate-route check in `route` stops costing O(n²) `to_hash` calls on APIs whose namespaces share relative paths - a contributor.
* [[ref]]([ref]): Document and test open (beginless/endless) `Range`s as a `values:`/`except_values:` alternative to a dedicated numericality validator - a contributor.
* [[ref]]([ref]): Remove `Grape::Util::InheritableValues`, resolving inheritable settings by walking `Grape::Util::InheritableSetting#parent` instead of layering a second chain of stores, and keep namespace settings in a plain Hash - a contributor.
* [[ref]]([ref]): Document the definition-time rejection of an `Array`/`Set` of an uncoercible element type introduced by [ref], and pin it with specs - a contributor.
* [[ref]]([ref]): Define `#hash` alongside the `eql?`/`==` pairs on `Grape::Endpoint`, `Grape::Util::InheritableSetting`, `Grape::Middleware::Stack::Middleware`, `Grape::ServeStream::StreamResponse` and `Grape::ServeStream::FileBody`, so equal objects hash alike in a `Hash`, `Set` or `uniq` - a contributor.
* [[ref]]([ref]): Return the compiled instance from `Grape::API::Instance.compile!` so `call` and `recognize_path` no longer re-read `@instance`, which a concurrent `change!` could nil between the two reads - a contributor.
* [[ref]]([ref]): Remove `http_digest`, which has had no strategy behind it since 2.0.0 and raised on the first request rather than when the API was defined (see UPGRADING) - a contributor.
* [[ref]]([ref]): Rename the `desc` `default` key to `default_response`, the name grape-swagger reads, deprecating `default` (see UPGRADING) - a contributor.
* [[ref]]([ref]): Take `as` as a keyword argument in `requires` and `optional` instead of carrying it in the options Hash, where it was dispatched as a no-op `AsValidator` - a contributor.
* [[ref]]([ref]): Extract the shared body of `requires` and `optional` into one private declaration, and drop `validate_attributes`, whose only step defaulted a type that no declaration could reach - a contributor.
* [[ref]]([ref]): Take `declared_params_scope` as a keyword argument in `push_declared_params` instead of stamping it into the caller's options Hash - a contributor.
* [[ref]]([ref]): Add `Grape::PrecompiledJson`, a body wrapper the JSON formatters serve verbatim instead of encoding a second time - a contributor.
* [[ref]]([ref]): Build an error response's backtrace only when `rescue_from ..., backtrace: true` asked for one (see UPGRADING) - a contributor.
* [[ref]]([ref]): Read `Grape.config[:param_builder]` instead of routing the per-request lookup through dry-configurable's `method_missing` - a contributor.
* [[ref]]([ref]): Write `route_info` into the path captures in `Grape::Router#process_route` instead of merging a second Hash into it - a contributor.
* [[ref]]([ref]): Test the `Grape::Util::PathNormalizer` fast path with two `String#include?` calls instead of a regexp - a contributor.
* [[ref]]([ref]): Return a bare Rack tuple from `Grape::Middleware::Formatter` instead of a `Rack::Response` the enclosing middleware immediately unwraps - a contributor.
* [[ref]]([ref]): Skip the query-string parse and the `script_name + path_info` concatenation during content negotiation when neither can affect the result - a contributor.
* [[ref]]([ref]): Skip path-param extraction for routes whose compiled pattern captures nothing, instead of re-running the regexp to build an empty Hash - a contributor.
* [[ref]]([ref]): Remove `Grape::Middleware::Versioner`'s `pattern` option, a leftover of the 2010 versioner that `versions:` superseded and the `version` DSL never exposed (see UPGRADING) - a contributor.
* [[ref]]([ref]): Include an endpoint's helpers once at compile time instead of on every request, so a request no longer builds a singleton class whose method cache starts cold (see UPGRADING) - a contributor.
* [[ref]]([ref]): Strip mount path and prefix in `Grape::Middleware::Versioner::Path` with `each` instead of `Enumerable#reduce` - a contributor.
* [[ref]]([ref]): Decide whether a request carries a body from the env, so `Grape::Middleware::Formatter` no longer builds a `Rack::Request` for GET, HEAD and OPTIONS - a contributor.
* [[ref]]([ref]): Resolve a format's content type through a plain Hash carrying both spellings instead of a `HashWithIndifferentAccess` that converts the key on every read - a contributor.
* [[ref]]([ref]): Add support for the HTTP `QUERY` method (RFC 10008), including the `query` DSL verb and parsing the request content into `params` - a contributor.
* [[ref]]([ref]): Share the content-type lookup and mime-type tables between middleware instances that register the same content types, instead of building a copy per API - a contributor.
* [[ref]]([ref]): Look registrations up in a plain Hash carrying both spellings instead of a `HashWithIndifferentAccess` - a contributor.
* [[ref]]([ref]): Resolve an API instance's cascade setting once at compile time instead of walking the settings chain on every request - a contributor.
* [[ref]]([ref]): Constrain the `:version` capture with a `Regexp` so Mustermann stops registering an identity param converter, which was defeating its `identity_params?` fast path on every path-versioned request - a contributor.
* [[ref]]([ref]): Read the path version off the route the router already matched instead of re-deriving it from `PATH_INFO` in `Grape::Middleware::Versioner::Path` - a contributor.
* [[ref]]([ref]): Resolve the params builder when `params` are first read rather than in every `Grape::Request` - a contributor.
* [[ref]]([ref]): Scrub the format extension rather than the whole request path when negotiating a format - a contributor.
* [[ref]]([ref]): Read the request method once in `default_status` instead of asking through `post?` and `delete?` - a contributor.
* [[ref]]([ref]): Cut per-request work out of the endpoint, validation and router paths: scan the router's compiled union by capture number rather than by name, skip the Array boxing in `AttributesIterator` for a flat scope, read a coerced attribute once instead of three times, and resolve the formatter's config and the coercers' type checks once at build time - a contributor.
* [[ref]]([ref]): Remove the deprecations announced in 3.2 and 3.3: `Grape::Router.normalize_path`, Hash access on middleware `Options` and their `DEFAULT_OPTIONS` constants, the positional options Hash for `auth`/`http_basic`/`desc`, a Hash returned from a `rescue_from` handler, and `@option` on validators (see UPGRADING) - a contributor.
* [[ref]]([ref]): Bring test suite line coverage to 100% - a contributor.
* [[ref]]([ref]): Improve test suite branch coverage - a contributor.
* [[ref]]([ref]): Standardize bare Ruby exception messages (`ArgumentError`, etc.) to lowercase, unpunctuated, matching Ruby's own core/stdlib style, and wrap interpolated values in backticks via `rubocop-exception_messages` - a contributor.

#### Fixes

* [[ref]]([ref]): Derive `Grape.deprecator`'s deprecation horizon from `Grape::VERSION` instead of the hardcoded `2.0` it has announced since 2023 - a contributor.
* [[ref]]([ref]): Stop eager loading `grape/testing`, so the module is opt-in as its 3.3 release note has always said instead of being installed in every process (see UPGRADING) - a contributor.
* [[ref]]([ref]): Update rubocop to 1.88.0 and rubocop-rspec to 3.10.2 - a contributor.
* [[ref]]([ref]): Enable `Style/MutableConstant`'s `Recursive` option, so a literal nested inside a frozen constant has to be frozen too - a contributor.
* [[ref]]([ref]): Guard `length`, `same_as` and `oneof` validators against non-hash params (500 → 400) - a contributor.
* [[ref]]([ref]): Fix line-anchored regexes: `type: JSON` payloads containing a blank line were silently coerced to `nil` - a contributor.
* [[ref]]([ref]): Remove request-time mutable state from Array and custom-type coercers, which also makes an `Array`/`Set` of an uncoercible element type raise when the API is defined instead of on the first request that supplies it (see UPGRADING) - a contributor.
* [[ref]]([ref]): Freeze coercers at construction, synchronize `Grape::Util::Cache` lookups, and assign `Route#regexp_capture_index` eagerly - a contributor.
* [[ref]]([ref]): Stop `present` entity autodetection from picking up a top-level `::Entity` constant - a contributor.
* [[ref]]([ref]): Make the `cascade` DSL getter return the configured value (`cascade false` read back as `true`) - a contributor.
* [[ref]]([ref]): Fix a cascading route handing over only to the last route registered for the path, making a middle version (3+ mounted versions with a catch-all) answer 406 - a contributor.
* [[ref]]([ref]): Fix `api.version` not being set for the root route of a path-versioned API (`GET /v1`) - a contributor.
* [[ref]]([ref]): Look an entity up by the presented object's own class before treating it as a collection, so `represent` is no longer skipped for models that respond to `#first` or `#klass` - a contributor.
* [[ref]]([ref]): Match `Accept` media types case-insensitively, so a differently-cased header still negotiates the content type and resolves a vendor version - a contributor.
* [[ref]]([ref]): Reject request params nested in more arrays than the block declares, instead of silently unwrapping them and passing validation, and report `type: Array[JSON]` errors against the element that failed - a contributor.
* [[ref]]([ref]): Warn at definition time when a `rescue_from` class is already covered by one registered earlier in the same scope, since the later handler never runs - a contributor.
* [[ref]]([ref]): Restore, behind a deprecation warning, the trailing positional options Hash of `requires`, `optional` and `use`, which [ref] turned into a parameter name - a contributor.
* [[ref]]([ref]): Update simplecov - a contributor.
* [[ref]]([ref]): Stop `use`, `helpers`, `rescue_from` and other registrations declared below a route from reaching it when an earlier registration had seeded the same key (see UPGRADING) - a contributor.
* [[ref]]([ref]): Keep a `:version` path capture in `params` when the API declares no version, instead of always dropping it as Grape's own - a contributor.
* [[ref]]([ref]): Tag path params as UTF-8 instead of leaving them ASCII-8BIT, so they compare equal to the non-ASCII literals an API declares (see UPGRADING) - a contributor.
* [[ref]]([ref]): Render `redirect`'s default message as the plain text its content type announces, instead of letting the API's formatter re-encode it (see UPGRADING) - a contributor.
* [[ref]]([ref]): Answer 500 instead of letting an exception escape the middleware stack when an error response cannot be rendered, exposing it on `rack.exception` and writing it to `rack.errors` so error trackers keep reporting it, with `Grape.config.raise_rendering_errors` to opt back out (see UPGRADING) - a contributor.
* [[ref]]([ref]): Expose an unhandled exception raised inside a `rescue_from` block on `rack.exception`, so error trackers report it instead of the generic 500 arriving silently - a contributor.
* [[ref]]([ref]): Let `rescue_from :grape_exceptions` take precedence over a catch-all registered as a class, so Grape errors keep their own status (see UPGRADING) - a contributor.
* [[ref]]([ref]): Define `Grape::Router::GreedyRoute#params_for` instead of letting the call fall through to the route's options Hash - a contributor.
* [[ref]]([ref]): Answer `Grape::Router::Route#success` and `#failure` from the description whichever way it was written - a contributor.
* [[ref]]([ref]): Read `Grape::Router::Route#default` from the description instead of from the options Hash's own default value, which was always `nil` - a contributor.
* [[ref]]([ref]): Apply a group's type check to `optional` the same way as `requires`, so a type supplied by an enclosing `with` is no longer invisible to it (see UPGRADING) - a contributor.
* [[ref]]([ref]): Pass `required` from `requires`/`optional` as an argument instead of writing a `presence` key into the caller's options, deprecating a user-supplied `presence` and letting a `with` block's `message` reach the presence validator (see UPGRADING) - a contributor.
* [[ref]]([ref]): Move the endpoint replacement behind `mount`'s private re-mounting path, deprecating the undocumented `refresh_already_mounted` option, and recognise a mount mapping by `Hash` rather than by `respond_to?(:each_pair)` (see UPGRADING) - a contributor.
* [[ref]]([ref]): Compile the router's optimized map from the registered routes, so a route declared with a verb outside `Grape::HTTP_SUPPORTED_METHODS` is served instead of being advertised in `Allow` and answered with 405 - a contributor.
* [[ref]]([ref]): Reject `error_formatter` without a formatter instead of registering `nil`, which left the format with no error formatter at all and answered every error for it with a failsafe 500 (see UPGRADING) - a contributor.
* [[ref]]([ref]): Make `Grape::ErrorFormatter.formatter_for` a lookup that answers `nil` for an unregistered format, like `Grape::Parser.parser_for`, and move the `default_error_formatter` / `Grape::ErrorFormatter::Txt` fallback to `Grape::Middleware::Error`, which owns it; `default_error_formatter` naming nothing registered now raises `Grape::Exceptions::UnknownErrorFormatter` instead of silently storing `Txt` (see UPGRADING) - a contributor.
* [[ref]]([ref]): Document and spec route `requirements` given as a Mustermann capture type, which constrains the match and hands the endpoint the converted value - a contributor.
* [[ref]]([ref]): Nest any `route_param` requirement under the param name, not just a Regexp, and reject the `requirements` shapes that have no param to attach to where they are written rather than on the first request - a contributor.
* [[ref]]([ref]): Stop reassigning method parameters across `lib`, so a parameter keeps the value its caller passed for the whole method; the `oneof` collection in `Grape::Validations::ParamsScope` no longer writes into the Hash it was given - a contributor.
* [[ref]]([ref]): Restore `Grape::Middleware::Formatter`'s in-place content-type negotiation as `ensure_content_type!`, which [ref] had turned into a copy of the response headers on every response - a contributor.
* [[ref]]([ref]): Copy response headers with `merge!` instead of `merge` in `Grape::API::Instance#call` and `Grape::Middleware::Error`, which allocated a `Grape::Util::Header` only to discard it - a contributor.
* [[ref]]([ref]): Stop `Grape::Endpoint::Options` from appending the default `'/'` into the path Array it was given, so declaring a route with an empty Array of paths inside a `namespace`, `resource`, `group` or `route_param` block no longer mutates the caller's Array — and raises `FrozenError` at boot when it is frozen - a contributor.
* [[ref]]([ref]): Correct the 4.0.0 release notes and file the `http_digest` removal note under `Upgrading to >= 4.0.0` - a contributor.

### 3.3.5 (2026-07-30)

#### Fixes

* [[ref]]([ref]): Fix `type: [A, B]` combined with `values:`/`except_values:` raising `IncompatibleOptionValues` at definition time - a contributor.
* [[ref]]([ref]): Fix `Grape::API::Instance.to_s` returning an empty string instead of the class name when the instance has no base (regression since 3.0.0) - a contributor.
* [[ref]]([ref]): Fix cascaded routes (`X-Cascade: pass`) leaking `route_info` and path captures into the next matched route's `route` and `params` - a contributor.

### 3.3.4 (2026-07-25)

#### Fixes

* [[ref]]([ref]): Fix `type: Array` combined with `values: [...]` list coercing to the guessed element type instead of `Array` - a contributor.

### 3.3.3 (2026-07-17)

#### Fixes

* [[ref]]([ref]): Fix `rescue_from Klass, rescue_subclasses: false` never rescuing — base-only handlers were written to and read from different settings stores - a contributor.
* [[ref]]([ref]): Escape error messages served with a parameterized `text/html` content-type (e.g. `text/html; charset=utf-8`) and warn when a bare Rack app is mounted under authentication - a contributor.
* [[ref]]([ref]): Stop mutating `Grape::Router`'s internal maps at request time for HTTP methods with no routes (data race on JRuby/TruffleRuby and unbounded growth) - a contributor.
* [[ref]]([ref]): Build HEAD/OPTIONS/405 helper routes from a copy of the inheritable settings instead of temporarily mutating the shared class-level settings during compilation - a contributor.

### 3.3.2 (2026-07-05)

#### Fixes

* [[ref]]([ref]): Fix middleware build crash when a top-level `::Options` constant is in scope - a contributor.

### 3.3.1 (2026-06-28)

#### Fixes

* [[ref]]([ref]): Avoid per-entry array allocation in `Request#build_headers` - a contributor.
* [[ref]]([ref]): Fix double wrap on json errors - a contributor.

### 3.3.0 (2026-06-20)

#### Features

* [[ref]]([ref]): Extract entity dsl and refactor :with to keyword argument - a contributor.
* [[ref]]([ref]): Extract `Grape::Endpoint.before_each` into `Grape::Testing` - a contributor.
* [[ref]]([ref]): Add `Grape::Middleware::PrecomputedContentTypes` to warm content-type caches on the parent middleware instance (opt-in via `include`); short-circuit `Middleware::Base#merge_headers` when no headers were set - a contributor.
* [[ref]]([ref]): Introduce `Grape::Util::Lazy::Base` for unified lazy-type dispatch - a contributor.
* [[ref]]([ref]): Skip `run_filters` and `endpoint_run_filters.grape` instrumentation when the filter list is empty - a contributor.
* [[ref]]([ref]): Readability refactors: case/when, guard clauses, small cleanups - a contributor.
* [[ref]]([ref]): Skip backtrace capture on internal validation exceptions - a contributor.
* [[ref]]([ref]): Consolidate user-registered rescue handler lookup into `Middleware::Error#registered_rescue_handler` backed by a shared `rescue_handler_from` primitive - a contributor.
* [[ref]]([ref]): Avoid empty-hash merges on request hot paths - a contributor.
* [[ref]]([ref]): Avoid allocating an empty array on every `StackableValues#[]` miss - a contributor.
* [[ref]]([ref]): Precompute the prefix list in `Middleware::Versioner::Path` - a contributor.
* [[ref]]([ref]): Replace per-request `Proc` allocation in `Router#transaction` with a `halt?` helper - a contributor.
* [[ref]]([ref]): Split `Versioner::Base#available_media_types` into an `attr_reader` plus `build_available_media_types` - a contributor.
* [[ref]]([ref]): Lift trailing `if/else` into guard clauses - a contributor.
* [[ref]]([ref]): Collapse `DSL::RequestResponse#extract_handler` type-dispatch into a `case`/`when` - a contributor.
* [[ref]]([ref]): Extract `Grape::Util::PathNormalizer` from `Grape::Router`; `Grape::Router.normalize_path` is now a deprecated alias - a contributor.
* [[ref]]([ref]): Reduce per-request allocations on the request hot path; migrate middleware options to `attr_reader` and freeze `@options` post-init - a contributor.
* [[ref]]([ref]): Introduce `Grape::Exceptions::ErrorResponse` value object to replace the implicit-schema Hash thrown via `throw` - a contributor.
* [[ref]]([ref]): Replace `.tap` usages in `lib/` with explicit local variables - a contributor.
* [[ref]]([ref]): Add `Grape::Endpoint#logger` so the API's configured logger is reachable inside route handlers, filters, and `rescue_from` blocks without a helper - a contributor.
* [[ref]]([ref]): Add `Grape.config.warn_on_helper_overrides` (off by default) to emit a warning when a helper method masks a `Grape::Endpoint` instance method - a contributor.
* [[ref]]([ref]): Refactor `ParamsScope#validates` and `ParamsDocumentation` around a frozen `Grape::Validations::ValidationsSpec` value object; the validations hash supplied by the DSL is no longer mutated and the helper chain becomes pure - a contributor.
* [[ref]]([ref]): Tighten six guard conditions in `lib/` via De Morgan and `blank?`/`present?`/`include?` rewrites; no behaviour change - a contributor.
* [[ref]]([ref]): Tighten dynamic `define_method` in `DSL::Callbacks` and `DSL::Routing` - a contributor.
* [[ref]]([ref]): Lift trailing `if/else` into guard clauses; tighten `Util::Lazy::ValueEnumerable` - a contributor.
* [[ref]]([ref]): Add `oneof:` option for `requires`/`optional` to accept a Hash parameter matching one of several variant schemas (resolves [[ref]]([ref])) - a contributor.
* [[ref]]([ref]): Normalize `==` / `eql?` aliasing across value-like classes - a contributor.
* [[ref]]([ref]): Tidy up `Grape::DeclaredParamsHandler` - a contributor.
* [[ref]]([ref]): Pass a `Grape::Exceptions::ErrorResponse` value object to `error_formatter#call` instead of separate kwargs - a contributor.
* [[ref]]([ref]): Drop unused `Grape::Middleware::Globals` and its `grape.request*` env constants - a contributor.
* [[ref]]([ref]): Convert `Grape::Exceptions::ErrorResponse` to a `Data` value object - a contributor.
* [[ref]]([ref]): Deprecate passing a positional options Hash to `Grape::DSL::Desc#desc`; pass options as keyword arguments. Add a grape-swagger integration spec - a contributor.
* [[ref]]([ref]): Introduce `Grape::Validations::CoerceOptions` value object for the internal coerce options - a contributor.
* [[ref]]([ref]): Use an internal `Grape::Validations::SharedOptions` value object in `Validators::Base` (public `opts` Hash contract unchanged) - a contributor.
* [[ref]]([ref]): Move content-type helpers from `Middleware::Base` into `PrecomputedContentTypes` - a contributor.
* [[ref]]([ref]): Refactor `DSL::Routing#version`: guard clause, explicit kwargs in place of `**options`, and a `Grape::DSL::VersionOptions` value object stored internally - a contributor.
* [[ref]]([ref]): Move declaration-coherence checks into `Grape::Validations::ValidationsSpec` - a contributor.
* [[ref]]([ref]): Encapsulate `Grape::Validations::Validators::Base` state behind readers; add `required?`/`allow_blank?` predicates - a contributor.
* [[ref]]([ref]): Reuse one `AttributesIterator` per validator and drop the unused `Enumerable` mixin - a contributor.
* [[ref]]([ref]): Deprecate passing a positional options Hash to `auth`/`http_basic`/`http_digest`; pass keyword arguments instead - a contributor.
* [[ref]]([ref]): Drop the dead `active_support/core_ext/hash/reverse_merge` require; call `ActiveSupport::HashWithIndifferentAccess.new(...)` directly at call sites - a contributor.
* [[ref]]([ref]): Extract `options_route_enabled` from the Endpoint options Hash into a dedicated `attr_accessor` - a contributor.
* [[ref]]([ref]): Collapse `Endpoint#run_validators` rescue branches via `ValidationErrors` flatten; `ValidationErrors#initialize` keyword renamed `errors:` → `exceptions:` - a contributor.
* [[ref]]([ref]): Drop `Enumerable` from `Grape::Exceptions::ValidationErrors` and remove its public `#each`; rewrite `#full_messages` to walk `#errors` directly - a contributor.
* [[ref]]([ref]): Middleware tidy-up — dedupe `Versioner::Base#build_available_media_types` (was emitting `application/vnd.<vendor>-<version>` once per content_type) and assorted `Formatter` cleanups (guard clauses, in-place merges, drop a no-op splat) - a contributor.
* [[ref]]([ref]): Generalize middleware options to per-class `Options` `Data` value objects (`Middleware::Error`, `::Formatter`, `::Versioner::Base`); expose them via a new `config` reader, keep `options` Hash for back-compat, deprecate `Options#[]` Hash-style access - a contributor.
* [[ref]]([ref]): Hoist `using:` / `except:` from `**opts` to explicit kwargs on `DSL::Parameters#requires` and `#optional` - a contributor.
* [[ref]]([ref]): Bump minimum required Ruby to 3.3 - a contributor.
* [[ref]]([ref]): Prune unused requires in `lib/grape.rb`; narrow `active_support/inflector` to `core_ext/string/inflections` - a contributor.
* [[ref]]([ref]): Readability pass: guard clauses and small extractions across `lib/` - a contributor.
* [[ref]]([ref]): Lazy-allocate `@api_class` and `@point_in_time_copies` on `Grape::Util::InheritableSetting` so unused settings layers don't carry an empty Hash and empty Array each - a contributor.
* [[ref]]([ref]): Lazy-allocate `@new_values` in `Grape::Util::BaseInheritable` so settings layers that only inherit never carry an empty Hash; readers in `InheritableValues`/`StackableValues` handle nil - a contributor.
* [[ref]]([ref]): `rescue_from` raises `ArgumentError` when a meta selector (`:all`, `:grape_exceptions`, `:internal_grape_exceptions`) is mixed with exception classes instead of silently dropping the classes - a contributor.
* [[ref]]([ref]): Normalize `Grape::Endpoint#options` into an immutable `Grape::Endpoint::Options` `Data` value object; Hash-style `[]` reads kept for back-compat - a contributor.
* [[ref]]([ref]): Merge routing args in place in `Router#process_route` instead of allocating a new Hash via `merge` - a contributor.
* [[ref]]([ref]): Lazy-allocate `Grape::Validations::ParamScopeTracker`'s identity-keyed hashes so validating requests that never use the index / qualifying-params trackers allocate no hash - a contributor.
* [[ref]]([ref]): Skip per-request `ActiveSupport::Notifications` payload and dispatch when no subscriber is listening, via private `instrument_<event>` guards on `Endpoint`/`Middleware::Formatter` - a contributor.
* [[ref]]([ref]): Inline `mustermann-grape` into `Grape::Router::MustermannPattern` and depend on `mustermann` directly - a contributor.
* [[ref]]([ref]): Build the `Grape::Cookies` jar only when a cookie is read or written (via a new `Grape::Request#cookies?` predicate gating response-cookie flushing), and drop the jar's now-redundant lazy-parse `Proc` - a contributor.
* [[ref]]([ref]): Tighten dependency lower bounds to their compatibility floors (`rack >= 2.2.4`, `zeitwerk >= 2.6`, `dry-configurable >= 1.0`) - a contributor.
* [[ref]]([ref]): Parse request bodies with `JSON.parse` in the stdlib JSON fallback, dropping the `create_additions: false` wrapper from [ref] (`JSON.parse` never honours `json_class`) - a contributor.

#### Fixes

* [[ref]]([ref]): Update rubocop to 1.86.0 and autocorrect offenses - a contributor.
* [[ref]]([ref]): Fix `Style/OptionalBooleanParameter` offenses - a contributor.
* [[ref]]([ref]): Fix `Grape::Validations::Types::CustomTypeCoercer` dropping symbolized hash keys for `Array`/`Set` types; refactor the class for readability - a contributor.
* [[ref]]([ref]): Fix `VariantCollectionCoercer#to_s` to return `"Array[Type, ...]"` notation instead of a raw object string - a contributor.
* [[ref]]([ref]): Fix README typos, remove obsolete Ruby 2.4 / Fixnum section, and replace incorrect `requires + values + allow_blank` note with a correct one covering `optional + values` semantics (closes [ref]) - a contributor.
* [[ref]]([ref]): Catch exceptions raised inside `rescue_from` blocks; new `rescue_from :internal_grape_exceptions` opt-in for unrecognised internal errors (resolves [[ref]]([ref])) - a contributor.
* [[ref]]([ref]): Fix `optional :foo, message: 'oops'` raising `UnknownValidator` - a contributor.
* [[ref]]([ref]): Fix structured error messages leaking the raw i18n key for an undefined optional step such as `summary` (closes [ref]) - a contributor.
* [[ref]]([ref]): Use `create_additions: false` in `Grape::Json.load` to prevent object instantiation via the `json_class` key when using the stdlib JSON fallback - a contributor.
* [[ref]]([ref]): Detect the `MultiXML` constant to avoid the multi_xml 0.9 `MultiXml` deprecation - a contributor.
* [[ref]]([ref]): Route `Grape::Json` through the non-deprecated `MultiJSON` API - a contributor.

### 3.2.1 (2026-04-16)

#### Fixes
* [[ref]]([ref]): Restore public `schema` reader on ContractScope validator - a contributor.

### 3.2.0 (2026-04-08)

#### Features

* [[ref]]([ref]): Extract `Grape::Util::Translation` for shared I18n fallback logic - a contributor.
* [[ref]]([ref]): Remove useless instance_variable_defined? checks - a contributor.
* [[ref]]([ref]): Remove TOC from README.md and danger-toc check - a contributor.
* [[ref]]([ref]): Refactor `ParamsScope` and `Parameters` DSL to use named kwargs - a contributor.
* [[ref]]([ref]): Drop `test-prof` dependency - a contributor.
* [[ref]]([ref]): Pass `attrs` directly to `AttributesIterator` instead of `validator` - a contributor.
* [[ref]]([ref]): Instantiate validators at definition time - a contributor.
* [[ref]]([ref]): Skip instrumentation in run_validators when no validators present - a contributor.
* [[ref]]([ref]): Added support for Rack 3.2.6 and better handling to rack exceptions - a contributor.
* [[ref]]([ref]): Use ruby 3.1 shorthand kwargs syntax - a contributor.
* [[ref]]([ref]): Minor ruby optimizations - a contributor.
* [[ref]]([ref]): Add `AGENTS.md` to please our future A.I. overlords - a contributor.

#### Fixes

* [[ref]]([ref]): Fix `UnknownAuthStrategy` raised when custom auth strategy class inherits from `Grape::Middleware::Auth::Base` - a contributor.
* [[ref]]([ref]): Fix `before_each` method to handle `nil` parameter correctly - a contributor.
* [[ref]]([ref]): Fix thread safety: move mutable `ParamsScope` state (`index`, `params_meeting_dependency`) into a per-request `ParamScopeTracker` stored in `Fiber[]` - a contributor.
* [[ref]]([ref]): Endpoint cleanup and minor optimizations - a contributor.
* [[ref]]([ref]): Exclude ruby 3.2 for rails_edge - a contributor.
* [[ref]]([ref]): Update actions/checkout to v6 - a contributor.

### 3.1.0 (2026-01-25)

#### Features

* [[ref]]([ref]): Refactor Router Architecture - a contributor.
* [[ref]]([ref]): Refactor API::Instance and reorganize DSL modules - a contributor.
* [[ref]]([ref]): Refactor router to simplify method signatures and reduce duplication - a contributor.
* [[ref]]([ref]): Compute available_media_types once - a contributor.
* [[ref]]([ref]): Refactor declared method - a contributor.
* [[ref]]([ref]): Refactor mime_types_for - a contributor.
* [[ref]]([ref]): Remove unnecessary path string duplication - a contributor.
* [[ref]]([ref]): Remove `try` method in codebase - a contributor.
* [[ref]]([ref]): Call `valid_encoding?` before scrub - a contributor.
* [[ref]]([ref]): Clean useless/not valuable dependencies - a contributor.
* [[ref]]([ref]): Drop support Ruby 3.0 and ActiveSupport 7.0 - a contributor.
* [[ref]]([ref]): Remove deprecated ParamsBuilders extensions - a contributor.
* [[ref]]([ref]): Endpoints are compiled when API is compiled - a contributor.
* [[ref]]([ref]): Explicit kwargs for `namespace` and `route_param` - a contributor.
* [[ref]]([ref]): Migrate Danger to use danger-pr-comment workflow - a contributor.

#### Fixes
    
* [[ref]]([ref]): Fix cascade reading - a contributor.
* [[ref]]([ref]): Restore support for `return` in endpoint blocks - a contributor.
* [[ref]]([ref]): Fix array allocation in base_route.rb - a contributor.
* Fix `before_each` method to handle `nil` parameter correctly - a contributor.

### 3.0.1 (2025-11-24)

#### Features

* [[ref]]([ref]): Update rubocop to 1.81.7 and fix style offenses - a contributor.
* [[ref]]([ref]): Add rails 8.1 to CI test matrix - a contributor.

#### Fixes

* [[ref]]([ref]): Fix helpers inheritance - a contributor.

### 3.0.0 (2025-11-15)

#### Features

* [[ref]]([ref]): Drop support ruby 2.7 and active_support 6.1 - a contributor.
* [[ref]]([ref]): Clean up deprecated code - a contributor.
* [[ref]]([ref]): Refactor Api description class - a contributor.
* [[ref]]([ref]): Deprecate `return` in endpoint execution - a contributor.
* [[ref]]([ref]): Refactor endpoint helpers and error middleware integration - a contributor.
* [[ref]]([ref]): Delegate `to_s` in Grape::API::Instance - a contributor.
* [[ref]]([ref]): Fix leaky slash when normalizing - a contributor.
* [[ref]]([ref]): Optimize api parameter documentation and memory usage - a contributor.
* [[ref]]([ref]): Replace `send` by `__send__` in codebase - a contributor.
* [[ref]]([ref]): Refactor settings DSL to use explicit methods instead of dynamic generation - a contributor.
* [[ref]]([ref]): Simplify settings DSL get_or_set method and optimize logger implementation - a contributor.
* [[ref]]([ref]): Refactor versioner middleware: simplify base class and improve consistency - a contributor.
* [[ref]]([ref]): Refactor route_setting internal usage to use inheritable_setting.route for improved consistency and performance - a contributor.
* [[ref]]([ref]): Remove `namespace_reverse_stackable` from public DSL interface and use direct inheritable_setting access - a contributor.
* [[ref]]([ref]): Remove `namespace_stackable_with_hash` from public interface and move to internal InheritableSetting - a contributor.
* [[ref]]([ref]): Enable branch coverage  - a contributor.
* [[ref]]([ref]): Add Rack 3.2 support with new gemfile and CI integration - a contributor.
* [[ref]]([ref]): Remove namespace_stackable and namespace_inheritable from public API - a contributor.
* [[ref]]([ref]): Remove manual toc and tod danger check - a contributor.
* [[ref]]([ref]): Avoid multiple mount pollution - a contributor.
* [[ref]]([ref]): Migrate from `ActiveSupport::Configurable` to `Dry::Configurable` - a contributor.
* [[ref]]([ref]): Modernize argument delegation for Ruby 3+ compatibility - a contributor.
* [[ref]]([ref]): Refactor coercer caching to use `Grape::Util::Cache` - a contributor.

#### Fixes

* [[ref]]([ref]): Limit helpers DSL public scope - a contributor.
* [[ref]]([ref]): Fix defaut format regression on */* - a contributor.
* [[ref]]([ref]): Fix warning message when overriding global registry key - a contributor.
* [[ref]]([ref]): Fix routes memoization - a contributor.
* [[ref]]([ref]): Keep `within_namespace` as part of our internal api - a contributor.
* [[ref]]([ref]): Remove `namespace_reverse_stackable_with_hash` from public scope - a contributor.
* [[ref]]([ref]): Update upgrading notes regarding `return` usage and simplify endpoint execution - a contributor.
* [[ref]]([ref]): Use `require_relative` instead of `$LOAD_PATH` in gemspec - a contributor.

### 2.4.0 (2025-06-18)

#### Features

* [[ref]]([ref]): Update RuboCop 1.71.2 - a contributor.
* [[ref]]([ref]): Delegate calls to inner objects - a contributor.
* [[ref]]([ref]): Use activesupport `try` pattern - a contributor.
* [[ref]]([ref]): Update normalize_path like Rails - a contributor.
* [[ref]]([ref]): Introduce params builder with symbolized short name - a contributor.
* [[ref]]([ref]): Drop ActiveSupport 6.0 - a contributor.
* [[ref]]([ref]): Delegate cookies management to `Grape::Request` - a contributor.
* [[ref]]([ref]): Remove `Grape::Http::Headers` and `Grape::Util::Lazy::Object` - a contributor.
* [[ref]]([ref]): Remove unused `Grape::Request::DEFAULT_PARAMS_BUILDER` constant - a contributor.
* [[ref]]([ref]): Add Ruby's option `enable_frozen_string_literal` in CI - a contributor.
* [[ref]]([ref]): Add `lint!` - a contributor.
* [[ref]]([ref]): Optimize hash alloc for middleware's default options - a contributor.
* [[ref]]([ref]): Update `Grape::Middleware::Auth::Base` - a contributor.
* [[ref]]([ref]): Update RuboCop 1.75.8 - a contributor.

#### Fixes

* [[ref]]([ref]): Fix validating nested json array params - a contributor.
* [[ref]]([ref]): Fix array allocation on mount - a contributor.
* [[ref]]([ref]): Fix middleware with keywords - a contributor.
* [[ref]]([ref]): Remove jsonapi related code - a contributor.
* [[ref]]([ref]): Formatting from header acts like versioning from header - a contributor.
* [[ref]]([ref]): Fix declared params optional array - a contributor.
* [[ref]]([ref]): Improve performance of query params parsing - a contributor.

### 2.3.0 (2025-02-08)

#### Features

* [[ref]]([ref]): Update RuboCop to 1.66.1 - a contributor.
* [[ref]]([ref]): Remove deprecated `file` method - a contributor.
* [[ref]]([ref]): Remove deprecated `except` and `proc` options in values validator - a contributor.
* [[ref]]([ref]): Remove deprecation `options` in `desc` - a contributor.
* [[ref]]([ref]): Optimize hash alloc - a contributor.
* [[ref]]([ref]): Optimize Grape::Path - a contributor.
* [[ref]]([ref]): Add rails 8.0 to CI - a contributor.
* [[ref]]([ref]): Dynamic registration for parsers, formatters, versioners - a contributor.
* [[ref]]([ref]): Add ruby 3.4 to CI - a contributor.

#### Fixes

* [[ref]]([ref]): Fix leaky modules in specs - a contributor.
* [[ref]]([ref]): Fix fetch_formatter api_format - a contributor.
* [[ref]]([ref]): Fix type: Set with values - a contributor.
* [[ref]]([ref]): Fix ContractScope's validator inheritance - a contributor.
* [[ref]]([ref]): Fixed typo in README - a contributor.
* [[ref]]([ref]): Require logger before active_support - a contributor.
* [[ref]]([ref]): Fix validators bad encoding - a contributor.
* [[ref]]([ref]): Fix endpoint's status when rescue_from without a block - a contributor.
* [[ref]]([ref]): Fix missing settings on mounted routes (when settings are identical) - a contributor.

### 2.2.0 (2024-09-14)

#### Features

* [[ref]]([ref]): Remove Grape::Util::Registrable - a contributor.
* [[ref]]([ref]): Refactor versioner middlewares - a contributor.
* [[ref]]([ref]): Add Rails 7.2 in CI workflow - a contributor.
* [[ref]]([ref]): MFA required when releasing - a contributor.

#### Fixes

* [[ref]]([ref]): Fix absence of original_exception and/or backtrace even if passed in error! - a contributor.
* [[ref]]([ref]): Fix rescue_from with invalid response - a contributor.
* [[ref]]([ref]): Fix rescue_from ValidationErrors exception - a contributor.
* [[ref]]([ref]): The `length` validator only takes effect for parameters with types that support `#length` method - a contributor.
* [[ref]]([ref]): Add `is:` param to length validator - a contributor.
* [[ref]]([ref]): Fix `Grape::Endpoint#inspect` method - a contributor.
* [[ref]]([ref]): Reduce object allocation when compiling - a contributor.

### 2.1.3 (2024-07-13)

#### Fixes

* [[ref]]([ref]): Fix repo coverage - a contributor.
* [[ref]]([ref]): Align `error!` method signatures across different places - a contributor.
* [[ref]]([ref]): Fix full path building for lateral scopes - a contributor.

### 2.1.2 (2024-06-28)

#### Fixes

* [[ref]]([ref]): Autocorrect cops - a contributor.
* [[ref]]([ref]): Remove unused Grape::Util::Accept::Header - a contributor.
* [[ref]]([ref]): Fix error message indices - a contributor.

### 2.1.1 (2024-06-22)

#### Features

* [[ref]]([ref]): Update RuboCop to 1.64.1 - a contributor.

#### Fixes

* [[ref]]([ref]): Fix context in rescue_from - a contributor.
* [[ref]]([ref]): Fix default response headers to work with Rack 3 - a contributor.

### 2.1.0 (2024/06/15)

#### Features

* [[ref]]([ref]): Deep merge for group parameter attributes - a contributor.
* [[ref]]([ref]): Add the `contract` DSL - a contributor.
* [[ref]]([ref]): Use a param value as the `default` value of other param - a contributor.
* [[ref]]([ref]): Allow to use instance variables values inside `rescue_from` - a contributor.
* [[ref]]([ref]): Take into account the `route_param` type in `recognize_path` - a contributor.
* [[ref]]([ref]): Use regex block instead of if - a contributor.
* [[ref]]([ref]): Allow to use `before/after/rescue_from` methods in any order when using `mount` - a contributor.
* [[ref]]([ref]): Drop support for Ruby 2.6 and Rails 5 - a contributor.
* [[ref]]([ref]): Optimize AttributeTranslator - a contributor.
* [[ref]]([ref]): Set `max-age` to 0 when `cookies.delete` - a contributor.
* [[ref]]([ref]): Add support for ruby 3.3 - a contributor.
* [[ref]]([ref]): Update `rubocop` to 1.59.0, `rubocop-performance` to 1.20.1 and `rubocop-rspec` to 2.25.0 - a contributor.
* [[ref]]([ref]): Grape::Deprecations will be raised when running specs  - a contributor.
* [[ref]]([ref]): Remove mime-types dependency in specs - a contributor.
* [[ref]]([ref]): Fix params method redefined warnings - a contributor.
* [[ref]]([ref]): Gem deprecations will raise a DeprecationWarning in specs - a contributor.
* [[ref]]([ref]): Remove rack-accept dependency - a contributor.
* [[ref]]([ref]): Drop support for rack 1.x series - a contributor.
* [[ref]]([ref]): Use `rack-contrib` jsonp instead of rack-jsonp - a contributor.
* [[ref]]([ref]): Replace autoload by zeitwerk - a contributor.
* [[ref]]([ref]): Replace `{}` with `Rack::Header` or `Rack::Utils::HeaderHash` - a contributor.
* [[ref]]([ref]): Isolate extensions within specific gemfile - a contributor.
* [[ref]]([ref]): Drop appraisals in favor of eval_gemfile - a contributor.
* [[ref]]([ref]): Use rack constants - a contributor.
* [[ref]]([ref]): Update coverallsapp github-action - a contributor.
* [[ref]]([ref]): Implement nested `with` support in parameter dsl - a contributor.
* [[ref]]([ref]): Fix some Rack::Lint - a contributor.
* [[ref]]([ref]): Add length validator - a contributor.
* [[ref]]([ref]): Remove builder as a dependency - a contributor.

#### Fixes

* [[ref]]([ref]): Fix setter methods for `Grape::Router::AttributeTranslator` - a contributor.
* [[ref]]([ref]): Remove route_xyz method_missing deprecation - a contributor.
* [[ref]]([ref]): Fix `declared` method for hash params with overlapping names - a contributor.
* [[ref]]([ref]): Fix markdown files for following 1-line format - a contributor.
* [[ref]]([ref]): Fix values validator for params wrapped in `with` block - a contributor.
* [[ref]]([ref]): Fix rubygems version within workflows - a contributor.
* [[ref]]([ref]): Fix edge workflow - a contributor.
* [[ref]]([ref]): Fix Rack::Lint missing content-type - a contributor.
* [[ref]]([ref]): Do not overwrite `route_param` with a regular one if they share same name - a contributor.
* [[ref]]([ref]): Replace method_missing in endpoint - a contributor.
* [[ref]]([ref]): Optimize memory alloc and retained - a contributor.
* [[ref]]([ref]): Rack 3.1 fixes - a contributor.

### 2.0.0 (2023/11/11)

#### Features

* [[ref]]([ref]): Added Rails 7.1 support - a contributor.
* [[ref]]([ref]): Set response headers based on Rack version - a contributor.
* [[ref]]([ref]): Reduce gem size by removing specs - a contributor.
* [[ref]]([ref]): Remove `Rack::Auth::Digest` - a contributor.

#### Fixes

* [[ref]]([ref]): Add missing requires - a contributor.
* [[ref]]([ref]): Default quality to 1.0 in the `Accept` header when omitted - a contributor.
* [[ref]]([ref]): Stripping the internals of `Grape::Endpoint` when `NoMethodError` is raised - a contributor.

### 1.8.0 (2023/08/30)

#### Features

* [[ref]]([ref]): Use ActiveSupport extensions - a contributor.
* [[ref]]([ref]): Use ActiveSupport deprecation - a contributor.
* [[ref]]([ref]): Use ActiveSupport inflector - a contributor.
* [[ref]]([ref]): Memory optimization when running validators - a contributor.
* [[ref]]([ref]): Use ActiveSupport configurable - a contributor.
* [[ref]]([ref]): Use custom messages in parameter validation with arity 1 - a contributor.
* [[ref]]([ref]): Stop yielding skip value - a contributor.
* [[ref]]([ref]): Allow specifying a handler for grape_exceptions - a contributor.
* [[ref]]([ref]): Fix unknown validator when using requires/optional with entity - a contributor.

#### Fixes

* [[ref]]([ref]): Documentation and specs for remountable configuration in params - a contributor.
* [[ref]]([ref]): Don't cache Class.instance_methods - a contributor.
* [[ref]]([ref]): Fix: allow custom validators that do not end with _validator - a contributor.
* [[ref]]([ref]): Adjust test expectations to conform to rack 3 - a contributor.

## 1.7.1 (2023/05/14)

#### Features

* [[ref]]([ref]): Dropped support for Ruby 2.5 - a contributor.
* [[ref]]([ref]): Updated rubocop to 1.41.0 - a contributor.
* [[ref]]([ref]): Fix cops and enables some - a contributor.
* [[ref]]([ref]): Rack < 3 and update rack-test - a contributor.
* [[ref]]([ref]): Rack >= 1.3.0 - a contributor.
* [[ref]]([ref]): Revisit GH workflows - a contributor.
* [[ref]]([ref]): Fix tests by pinning rack-test to < 2.1 - a contributor.
* [[ref]]([ref]): Fix YARD docs markdown rendering - a contributor.
* [[ref]]([ref]): Remove maruku and rubocop-ast as direct development/testing dependencies - a contributor.
* [[ref]]([ref]): Introduce Docker to local development - a contributor.
* [[ref]]([ref]): Change edge test workflows only run on demand - a contributor.
* [[ref]]([ref]): Expose default in the description dsl - a contributor.

#### Fixes

* [[ref]]([ref]): Fix, do not use kwargs for empty args  - a contributor.
* [[ref]]([ref]): Fixed autoloading of InvalidValue - a contributor.
* [[ref]]([ref]): Update rspec - a contributor.
* [[ref]]([ref]): Update rubocop - a contributor.
* [[ref]]([ref]): Fix using endless ranges for values parameter - a contributor.

### 1.7.0 (2022/12/20)

#### Features

* [[ref]]([ref]): Added `do_not_document!` for disabling documentation to internal APIs - a contributor.
* [[ref]]([ref]): Add support for Ruby 3.1 - a contributor.
* [[ref]]([ref]): Upgraded to rspec 3.11.0 - a contributor.
* [[ref]]([ref]): Split CI matrix, extract edge - a contributor.
* [[ref]]([ref]): Upgraded to RuboCop 1.25.1 - a contributor.
* [[ref]]([ref]): Fixed validation regression on Numeric type introduced in 1.3 - a contributor.
* [[ref]]([ref]): Standardized English error messages - a contributor.
* [[ref]]([ref]): Added error on param init when provided type does not have `[]` coercion method, previously validation silently failed for any value - a contributor.
* [[ref]]([ref]): Error middleware support using rack util's symbols as status - a contributor.
* [[ref]]([ref]): Fix exception super - a contributor.
* [[ref]]([ref]), [[ref]]([ref]): Added :evaluate_given to declared(params) - a contributor.

#### Fixes

* [[ref]]([ref]): Explicitly require `bigdecimal` and `date` - a contributor.
* [[ref]]([ref]): Autoload types and validators - a contributor.
* [[ref]]([ref]): Fix kwargs support in shared params definition - a contributor.
* [[ref]]([ref]): Do not collect params in route settings - a contributor.
* [[ref]]([ref]): Remove non-UTF8 characters from format before generating JSON error - a contributor.
* [[ref]]([ref]): Rename `MissingGroupType` and `UnsupportedGroupType` exceptions - a contributor.
* [[ref]]([ref]): Fix a breaking change in `Grape::Validations` provided in 1.6.1 - a contributor.
* [[ref]]([ref]): Add deprecation warning for `UnsupportedGroupTypeError` and `MissingGroupTypeError` - a contributor.
* [[ref]]([ref]): Raise `Grape::Exceptions::MultipartPartLimitError` from Rack when too many files are uploaded - a contributor.
* [[ref]]([ref]): Fix code coverage - a contributor.
* [[ref]]([ref]): Fix an unexpected backtick - a contributor.

### 1.6.2 (2021/12/30)

#### Fixes

* [[ref]]([ref]): Revert the changes for autoloading provided in 1.6.1 - a contributor.

### 1.6.1 (2021/12/28)

#### Features

* [[ref]]([ref]): Add support for `passwords_hashed` param for `digest_auth` - a contributor.
* [[ref]]([ref]): Added Rails 7 support - a contributor.

#### Fixes

* [[ref]]([ref]): Require main active_support lib before any of its extension definitions - a contributor.
* [[ref]]([ref]): Fixed the broken ruby-head NoMethodError spec - a contributor.
* [[ref]]([ref]): Memoize the result of Grape::Middleware::Base#response - a contributor.
* [[ref]]([ref]): Add validators module to all validators - a contributor.
* [[ref]]([ref]): Fix random mock spec error - a contributor.
* [[ref]]([ref]): Add rubocop-rspec - a contributor.
* [[ref]]([ref]): Autoload Validations/Validators - a contributor.
* [[ref]]([ref]): Autoload Validations/Types - a contributor.

### 1.6.0 (2021/10/04)

#### Features

* [[ref]]([ref]): Upgrade dev deps & drop Ruby 2.4.x support - a contributor.

#### Fixes

* [[ref]]([ref]): Fix: OPTIONS fails if matching all routes - a contributor.
* [[ref]]([ref]): Fix: `default` validator fails if preceded by `as` validator - a contributor.
* [[ref]]([ref]): Call `super` in `API.inherited` - a contributor.
* [[ref]]([ref]): Fix: rename parameters when using `:as` (behaviour and grape-swagger documentation) - a contributor.

### 1.5.3 (2021/03/07)

#### Fixes

* [[ref]]([ref]): Handle EOFError from Rack when given an empty multipart body - a contributor.
* [[ref]]([ref]): Corrected a hash modification while iterating issue - a contributor.
* [[ref]]([ref]): Fix: `coerce_with` is now called for params with `nil` value - a contributor.

### 1.5.2 (2021/02/06)

#### Features

* [[ref]]([ref]): Custom types can set a message to be used in the response when invalid - a contributor.
* [[ref]]([ref]): Ruby 3.0 compatibility - a contributor.
* [[ref]]([ref]): Enable GitHub Actions with updated RuboCop and Danger - a contributor.

#### Fixes

* [[ref]]([ref]): Fix compatibility issue with activesupport 6.1 and XML serialization of arrays - a contributor.
* [[ref]]([ref]): Fix typos - a contributor.
* [[ref]]([ref]): Fix Ruby 2.7 keyword deprecation warning in validators/coerce - a contributor.
* [[ref]]([ref]): Use #ruby2_keywords for correct delegation on Ruby <= 2.6, 2.7 and 3 - a contributor.
* [[ref]]([ref]): Fix configuration method inside namespaced params - a contributor.

### 1.5.1 (2020/11/15)

#### Fixes

* [[ref]]([ref]): Fix validation error when Required Array nested inside an optional array, for Multiparam validators - a contributor.
* [[ref]]([ref]): Fix validation error when Required Array nested inside an optional array - a contributor.
* [[ref]]([ref]): Fix a performance issue with dependent params - a contributor.
* [[ref]]([ref]): Fix warnings about redefined attribute accessors in `AttributeTranslator` - a contributor.
* [[ref]]([ref]): Fix 2.7 deprecation warning in validator_factory - a contributor.
* [[ref]]([ref]): Fix declared_params regression with multiple allowed types - a contributor.
* [[ref]]([ref]): Fix 2.7 deprecation warning in middleware/stack - a contributor.

### 1.5.0 (2020/10/05)

#### Fixes

* [[ref]]([ref]): Fix Ruby 2.7 keyword deprecation warning - a contributor.
* [[ref]]([ref]): Ensure complete declared params structure is present - a contributor.
* [[ref]]([ref]): Added truffleruby to Travis-CI - a contributor.
* [[ref]]([ref]): Specify order of mounting Grape with Rack::Cascade in README - a contributor.
* [[ref]]([ref]): Set `Cache-Control` header only for streamed responses - a contributor.
* [[ref]]([ref]): Correct an example params in Include Missing doc - a contributor.
* [[ref]]([ref]): Fix ruby 2.7 keyword deprecations - a contributor.
* [[ref]]([ref]): Skip to set default value unless `meets_dependency?` - a contributor.
* [[ref]]([ref]): Fix redundant dependency check - a contributor.
* [[ref]]([ref]): Fix nested coercion - a contributor.
* [[ref]]([ref]): Fix retaining setup blocks when remounting APIs - a contributor.

### 1.4.0 (2020/07/10)

#### Features

* [[ref]]([ref]): Un-deprecate stream-like objects - a contributor.
* [[ref]]([ref]): Drop support for Ruby 2.4 - a contributor.
* [[ref]]([ref]): Upgraded Rubocop to 0.84.0 - a contributor.
* [[ref]]([ref]): Simplify logic for defining declared params - a contributor.
* [[ref]]([ref]): Make route information available for hooks when the automatically generated endpoints are invoked - a contributor.

#### Fixes

* [[ref]]([ref]): Coerce empty String to `nil` for all primitive types except `String` - a contributor.
* [[ref]]([ref]): Fix Ruby 2.7 deprecation warning in `Grape::Middleware::Base#initialize` - a contributor.
* [[ref]]([ref]): Fix `Grape.eager_load!` and `compile!` - a contributor.
* [[ref]]([ref]): Fix memory leak in path normalization - a contributor.

### 1.3.3 (2020/05/23)

#### Features

* [[ref]]([ref]): Grape Enterprise support is now available [via TideLift](https://tidelift.com/subscription/request-a-demo?utm_source=rubygems-grape&utm_medium=referral&utm_campaign=enterprise) - a contributor.
* [[ref]]([ref]): Travis - update rails versions - a contributor.
* [[ref]]([ref]): Travis - update ruby versions - a contributor.
* [[ref]]([ref]): Refactor route public_send to AttributeTranslator - a contributor.

#### Fixes

* [[ref]]([ref]): Coerce an empty string to nil in case of the bool type - a contributor.
* [[ref]]([ref]): Modify declared for nested array and hash - a contributor.
* [[ref]]([ref]): Fix a regression with Array of type nil - a contributor.
* [[ref]]([ref]): Coercing of nested arrays - a contributor.
* [[ref]]([ref]): Fix broken multiple mounts - a contributor.

### 1.3.2 (2020/04/12)

#### Features

* [[ref]]([ref]): Reduce array allocation - a contributor.
* [[ref]]([ref]): Reduce MatchData allocation - a contributor.
* [[ref]]([ref]): Reduce total allocated arrays - a contributor.
* [[ref]]([ref]): Reduce total retained regexes - a contributor.

#### Fixes

* [[ref]]([ref]): Ensure `Float` params are correctly coerced to `BigDecimal` - a contributor.
* [[ref]]([ref]): Fix a regression with an array of a custom type - a contributor.
* [[ref]]([ref]): Fix a regression in `coerce_with` when coercion returns `nil` - a contributor.
* [[ref]]([ref]): Fix Decimal type category - a contributor.
* [[ref]]([ref]): Avoid coercing parameter with multiple types to an empty Array - a contributor.

### 1.3.1 (2020/03/11)

#### Features

* [[ref]]([ref]): Content types registrable - a contributor.
* [[ref]]([ref]): Upgraded Rubocop to 0.80.1 - a contributor.
* [[ref]]([ref]): Objects allocation optimization (lazy_lookup) - a contributor.

#### Fixes

* [[ref]]([ref]): Fix explicit rescue StandardError - a contributor.
* [[ref]]([ref]): Rubocop fixes - a contributor.
* [[ref]]([ref]): Fix: "undefined instance variables" and "method redefined" warnings - a contributor.
* [[ref]]([ref]): Fix typos in README - a contributor.
* [[ref]]([ref]): Lazy join allow header - a contributor.
* [[ref]]([ref]): Re-add exactly_one_of mutually exclusive error message - a contributor.
* [[ref]]([ref]): Skip validation for a file if it is optional and nil - a contributor.
* [[ref]]([ref]): Ensure classes/modules listed for autoload really exist - a contributor.
* [[ref]]([ref]): Fix BigDecimal coercion - a contributor.
* [[ref]]([ref]): Fix args forwarding in Grape::Middleware::Stack#merge_with for ruby 2.7.0 - a contributor.
* [[ref]]([ref]): Refactor the full_messages method and stop overriding full_message - a contributor.
* [[ref]]([ref]): Comply with Rack spec, fix `undefined method [] for nil:NilClass` error when upgrading Rack - a contributor.

### 1.3.0 (2020/01/11)

#### Features

* [[ref]]([ref]): Add support for Ruby 2.7 - a contributor.
* [[ref]]([ref]): Relax `dry-types` dependency version - a contributor.
* [[ref]]([ref]): Reduces `attribute_translator` string allocations - a contributor.
* [[ref]]([ref]): Reduces number of regex string allocations - a contributor.
* [[ref]]([ref]): Optimizes retained memory methods - a contributor.
* [[ref]]([ref]): Adds frozen string literal - a contributor.
* [[ref]]([ref]): Gets rid of a needless step in `HashWithIndifferentAccess` - a contributor.
* [[ref]]([ref]): Adds project metadata to the gemspec - a contributor.
* [[ref]]([ref]): Replaces Virtus with dry-types - a contributor.
* [[ref]]([ref]): Moves block call to separate method so it can be spied on - a contributor.

#### Fixes

* [[ref]]([ref]): Fix typos in README - a contributor.
* [[ref]]([ref]): The values validator must properly work with booleans - a contributor.
* [[ref]]([ref]): Consider the allow_blank option in the values validator - a contributor.
* [[ref]]([ref]): Careful check for empty params - a contributor.
* [[ref]]([ref]): Fixes issue when using namespaces in `Grape::API::Instance` mounted directly - a contributor.

### 1.2.5 (2019/12/01)

#### Features

* [[ref]]([ref]): Introduces LazyBlock to generate expressions that will executed at mount time - a contributor.
* [[ref]]([ref]): Helper methods to access controller context from middleware - a contributor.
* [[ref]]([ref]): Micro optimizations in allocating hashes and arrays - a contributor.
* [[ref]]([ref]): Allows Grape to load files on startup rather than on the first call - a contributor.
* [[ref]]([ref]): Adds outside configuration to Grape with `configure` - a contributor.
* [[ref]]([ref]): Run specs in random order - a contributor.

#### Fixes

* [[ref]]([ref]): Update access to rack constant - a contributor.
* [[ref]]([ref]): Drop old appraisals - a contributor.
* [[ref]]([ref]): Make sure `Grape::Valiations::AtLeastOneOfValidator` properly treats nested params in errors - a contributor.
* [[ref]]([ref]): Allows `Grape::API` to behave like a Rack::app in some instances where it was misbehaving - a contributor.
* [[ref]]([ref]): Refactor `ValidatorFactory` to improve memory allocation - a contributor.
* [[ref]]([ref]): Define boolean for `Grape::Api::Instance` - a contributor.
* [[ref]]([ref]): Allow nested params renaming (Hash/Array) - a contributor.
* [[ref]]([ref]): Fix multiple params validators to return correct messages for nested params - a contributor.
* [[ref]]([ref]): Fixes configuration within given or mounted blocks - a contributor.
* [[ref]]([ref]): Fix bloat in released gem - a contributor.

### 1.2.4 (2019/06/13)

#### Features

* [[ref]]([ref]): Makes the `configuration` hash widely available - a contributor.
* [[ref]]([ref]): Adds `finally` on the API - a contributor.
* [[ref]]([ref]): Fix issue with empty headers after `error!` method call - a contributor.

#### Fixes

* [[ref]]([ref]): Fix NoMethodError with none hash params - a contributor.
* [[ref]]([ref]): Fix const errors being hidden by bug in `const_missing` - a contributor.

### 1.2.3 (2019/01/16)

#### Features

* [[ref]]([ref]): Adds `same_as` validator - a contributor.
* [[ref]]([ref]): Allows to set the `ParamBuilder` globally - a contributor.

#### Fixes

* [[ref]]([ref]): `allow_blank` called after `as` when the original param is not blank - a contributor.
* [[ref]]([ref]): Enforce `:tempfile` to be a `Tempfile` object in `File` validator - a contributor.

### 1.2.2 (2018/12/07)

#### Features

* [[ref]]([ref]): Support `body_name` in `desc` block - a contributor.
* [[ref]]([ref]): Support `security` in `desc` block - a contributor.

#### Fixes

* [[ref]]([ref]): Fix: memory leak not releasing `call` method calls from setup - a contributor.
* [[ref]]([ref]), [[ref]]([ref]): Restores `self` sanity - a contributor.

### 1.2.1 (2018/11/28)

#### Fixes

* [[ref]]([ref]): `to_s` on a mounted class now responses with the API name - a contributor.

### 1.2.0 (2018/11/26)

#### Features

* [[ref]]([ref]): Add ruby 2.5 support, drop 2.2. Update rails version in travis - a contributor.
* [[ref]]([ref]): Adds the ability to re-mount all endpoints in any location - a contributor.
* [[ref]]([ref]): Fix vendor/subtype parsing of an invalid Accept header - a contributor.
* [[ref]]([ref]): Support `summary`, `hidden`, `deprecated`, `is_array`, `nickname`, `produces`, `consumes`, `tags` options in `desc` block - a contributor.

#### Fixes

* [[ref]]([ref]): Fix crash when available locales are enforced but fallback locale unavailable - a contributor.
* [[ref]]([ref]): Validate response returned by the exception handler - a contributor.
* [[ref]]([ref]): Add documented but not implemented ability to `.insert` a middleware in the stack - a contributor.
* [[ref]]([ref]): Fix route requirements bug - a contributor, a contributor.
* [[ref]]([ref]): Fix support in `given` for aliased params - a contributor.
* [[ref]]([ref]): Support nested dependent parameters - a contributor, a contributor.
* [[ref]]([ref]): Raise validation error when optional hash type parameter is received string type value and exactly_one_of be used - a contributor.

### 1.1.0 (2018/8/4)

#### Features

* [[ref]]([ref]): Instrument serialization as `'format_response.grape'` - a contributor.

#### Fixes

* [[ref]]([ref]): Fix unsafe HTML rendering on errors - a contributor.
* [[ref]]([ref]): Update appraisal for rails_edge - a contributor.
* [[ref]]([ref]): Fix expanding load_path in gemspec - a contributor.
* [[ref]]([ref]): Use 415 when request body is of an unsupported media type - a contributor.
* [[ref]]([ref]): Fix param aliases with 'given' blocks - a contributor.

### 1.0.3 (2018/4/23)

#### Fixes

* [[ref]]([ref]): Fix shared params with exactly_one_of - a contributor.
* [[ref]]([ref]): Fix dependent parameter validation using `given` when parameter is a `Hash` - a contributor.
* [[ref]]([ref]): Fix translating error when passing symbols as params in custom validations - a contributor.
* [[ref]]([ref]): Allow rescue from non-`StandardError` exceptions - a contributor.
* [[ref]]([ref]): Fix a circular dependency warning due to router being loaded by API - a contributor.
* [[ref]]([ref]): Fix `include_missing` behavior for aliased parameters - a contributor.
* [[ref]]([ref]): Allow rescue from non-`StandardError` exceptions to use default error handling - a contributor.
* [[ref]]([ref]): Allow custom Grape exception handlers when the built-in exception handling is enabled - a contributor.

### 1.0.2 (2018/1/10)

#### Features

* [[ref]]([ref]): Avoid coercion of a value if it is valid - a contributor.
* [[ref]]([ref]): Removes yard docs - a contributor.
* [[ref]]([ref]): Added danger-toc, verify correct TOC in README - a contributor.
* [[ref]]([ref]): Automatically coerce arrays and sets of types that implement a `parse` method - a contributor.

#### Fixes

* [[ref]]([ref]): Fix wrong transformation of empty Array in declared params - a contributor.
* [[ref]]([ref]): Fix catch-all hiding multiple versions of an endpoint after the first definition - a contributor.
* [[ref]]([ref]): Optional nested array validation - a contributor.
* [[ref]]([ref]): Fix `rescue_from :all` documentation - a contributor.
* [[ref]]([ref]): Improved startup performance during API method generation - a contributor.
* [[ref]]([ref]): Fix infinite loop when mounting endpoint with same superclass - a contributor.

### 1.0.1 (2017/9/8)

#### Features

* [[ref]]([ref]): Add the original exception to the error_formatter the original exception - a contributor.
* [[ref]]([ref]): Make helpers available in subclasses - a contributor.
* [[ref]]([ref]): Add parameter alias (`as`) - a contributor.

#### Fixes

* [[ref]]([ref]): Fix missing backtrace that was not being bubbled up to the `error_formatter` - a contributor.
* [[ref]]([ref]): Handle deeply-nested dependencies correctly - a contributor, a contributor.
* [[ref]]([ref]): Treat StandardError from explicit values validator proc as false - a contributor.

### 1.0.0 (2017/7/3)

#### Features

* [[ref]]([ref]): Replace `Hashie::Mash` parameters with `ActiveSupport::HashWithIndifferentAccess` - a contributor, a contributor.
* [[ref]]([ref]): Add `except_values` validator to replace `except` option of `values` validator - a contributor.
* [[ref]]([ref]): Instrument validators with ActiveSupport::Notifications - a contributor.
* [[ref]]([ref]): Add ability to include an array of modules as helpers - a contributor.
* [[ref]]([ref]): Removed `multi_json` and `multi_xml` dependencies - a contributor.
* [[ref]]([ref]): Add extra specs for Boolean type field - a contributor.

#### Fixes

* [[ref]]([ref]): Declared now returns declared options using the class that params is set to use - a contributor.
* [[ref]]([ref]): Silence warnings - a contributor.
* [[ref]]([ref]): Fix default and type validator when values is a Hash with no value attribute - a contributor.
* [[ref]]([ref]): Handle `given` correctly when nested in Array params - a contributor, a contributor.
* [[ref]]([ref]): Don't share validator instances between requests - a contributor.

### 0.19.2 (2017/4/12)

#### Features

* [[ref]]([ref]): Added code coverage w/Coveralls - a contributor.
* [[ref]]([ref]): Add `proc` option to `values` validator to allow custom checks - a contributor.
* [[ref]]([ref]): Include nil values for missing nested params in declared - a contributor.
* [[ref]]([ref]): Bugs in declared method - make sure correct options var is used and respect include missing for non children params - a contributor.

#### Fixes

* [[ref]]([ref]): Make versioner consider the mount destination path - a contributor.
* [[ref]]([ref]): Fix delete status with a return value - a contributor.
* [[ref]]([ref]): You can once again pass `nil` to optional attributes with `values` validation set - a contributor.
* [[ref]]([ref]): Fix rainbow gem installation failure above ruby 2.3.3 on travis-ci - a contributor.
* [[ref]]([ref]): Fix performance issue introduced by duplicated calls in StackableValue#[] - a contributor.
* [[ref]]([ref]): Fix declared params bug with nested namespaces - a contributor.
* [[ref]]([ref]): Fix values validator when value is empty array and apply except to input array - a contributor.
* [[ref]]([ref]), [[ref]]([ref]): Upgrade mustermann-grape to 1.0.0 - a contributor.
* [[ref]]([ref]): [[ref]]([ref]): Use default_format when Content-type is missing and respond with 406 when Content-type is invalid - a contributor.

### 0.19.1 (2017/1/9)

#### Features

* [[ref]]([ref]): Updated `invalid_versioner_option` translation - a contributor.
* [[ref]]([ref]): Added support for ruby 2.4 - a contributor, a contributor.

#### Fixes

* [[ref]]([ref]): Fix: avoid failing even if given path does not match with prefix - a contributor, a contributor.
* [[ref]]([ref]): Fix: return 200 as default status for DELETE - a contributor.

### 0.19.0 (2016/12/18)

#### Features

* [[ref]]([ref]): Allowed use of regexp validator with arrays - a contributor.
* [[ref]]([ref]): Added group attributes for parameter definitions - a contributor.
* [[ref]]([ref]): Set 204 as default status for DELETE - a contributor.

#### Fixes

* [[ref]]([ref]): Run `before` and `after` callbacks, but skip the rest when handling OPTIONS - a contributor.
* [[ref]]([ref]), [[ref]]([ref]): Fix: priority of ANY routes - a contributor, a contributor.
* [[ref]]([ref]): Fix: deeply nested parameters are included within `#declared(params)` - a contributor.
* [[ref]]([ref]): Fix: inconsistent validation for multiple parameters - a contributor.
* [[ref]]([ref]): Reduced warnings caused by instance variables not initialized - a contributor.

### 0.18.0 (2016/10/7)

#### Features

* [[ref]]([ref]): Used the ruby-grape-danger gem for PR linting - a contributor.
* [[ref]]([ref]): Implemented except in values validator - a contributor.
* [[ref]]([ref]): Dropped support for Ruby 2.0 - a contributor.
* [[ref]]([ref]): Switched to Ruby-2.x+ syntax - a contributor.
* [[ref]]([ref]): Support `fail_fast` param validation option - a contributor.

#### Fixes

* [[ref]]([ref]): Fix: skip validations in inactive given blocks - a contributor.
* [[ref]]([ref]): Fix: support inserting middleware before/after anonymous classes in the middleware stack - a contributor.
* [[ref]]([ref]): Fix: ensure calling before filters when receiving OPTIONS request - a contributor, a contributor.
* [[ref]]([ref]): Fix: coercion and lambda fails params validation - a contributor.

### 0.17.0 (2016/7/29)

#### Features

* [[ref]]([ref]): Middleware can be inserted before or after default Grape middleware - a contributor.
* [[ref]]([ref]): Allowed inserting middleware at arbitrary points in the middleware stack - a contributor.
* [[ref]]([ref]): Stored `message_key` on `Grape::Exceptions::Validation` - a contributor.
* [[ref]]([ref]): Added `rescue_from :grape_exceptions` - allow Grape to use the built-in `Grape::Exception` handing and use `rescue :all` behavior for everything else - a contributor.
* [[ref]]([ref]): Extended `given` to receive a `Proc` - a contributor.
* [[ref]]([ref]): Added an automated PR linter - a contributor.

#### Fixes

* [[ref]]([ref]): Fix array indicies in error messages - a contributor.
* [[ref]]([ref]): Fix 'before' being called twice when using not allowed method - a contributor.
* [[ref]]([ref]): Fix for `env` inside `before` when using not allowed method - a contributor.
* [[ref]]([ref]): Try to dup non-frozen default params with each use - a contributor.
* [[ref]]([ref]): Fix for `declared(params)` inside `route_param` - a contributor.
* [[ref]]([ref]): Fix priority of `rescue_from` clauses applying - a contributor.
* [[ref]]([ref]): Fix finding exception handler in error middleware - a contributor.
* [[ref]]([ref]): Fix `allow_blank: false` for `Time` attributes with valid values causes `NoMethodError` - a contributor.
* [[ref]]([ref]): Fix parameter validation with an empty optional nested `Array` - a contributor.
* [[ref]]([ref]): Fix multiple version definitions for path versioning - a contributor.
* [[ref]]([ref]): Fix `declared(params, include_parent_namespaces: false)` - a contributor.
* [[ref]]([ref]): Avoid polluting `Grape::Middleware::Error` - a contributor.
* [[ref]]([ref]): Concat parent declared params with current one - a contributor, a contributor, a contributor.

### 0.16.2 (2016/4/12)

#### Features

* [[ref]]([ref]): Fix global functions polluting Grape::API scope - a contributor.
* [[ref]]([ref]): Expose Route#options - a contributor.

#### Fixes

* [[ref]]([ref]): Don't include fixed named captures as route params - a contributor.
* [[ref]]([ref]): Avoid evaluating the same route twice - a contributor, a contributor.
* [[ref]]([ref]): Return 405 correctly even if version is using as header and wrong request method - a contributor, a contributor.

### 0.16.1 (2016/4/3)

#### Features

* [[ref]]([ref]): Replace rack-mount with new router - a contributor.
* [[ref]]([ref]): Serve files without using FileStreamer-like object - a contributor.
* [[ref]]([ref]): Implement Grape::API.recognize_path - a contributor.

#### Fixes

* [[ref]]([ref]): Params: Fix coerce_with helper with Array types - a contributor.
* [[ref]]([ref]): Fix wrong behavior for OPTIONS and HEAD requests with catch-all - a contributor, a contributor.
* [[ref]]([ref]): Add `register` keyword for adding customized parsers and formatters - a contributor.
* [[ref]]([ref]): Do not modify Hash argument to `error!` - a contributor.

### 0.15.0 (2016/3/8)

#### Features

* [[ref]]([ref]): Store `message_key` on `Grape::Exceptions::Validation` - a contributor.
* [[ref]]([ref]): Helpers are now available inside `rescue_from` - a contributor.
* [[ref]]([ref]): Allow multiple parameters in `given`, which behaves as if the scopes were nested in the inputted order - a contributor.
* [[ref]]([ref]): Call `after` of middleware on error - a contributor.
* [[ref]]([ref]): Add `header` support for middleware - a contributor.
* [[ref]]([ref]): Allow default to be a subset or equal to allowed values without raising IncompatibleOptionValues - a contributor.
* [[ref]]([ref]): Allow param type definition in `route_param` - a contributor.
* [[ref]]([ref]): Allow Proc, Symbol or String in `rescue_from with: ...` - a contributor.
* [[ref]]([ref]): Support `Rack::Sendfile` middleware - a contributor.
* [[ref]]([ref]): Add a warning for errors appearing in `after` callbacks - a contributor.
* [[ref]]([ref]): Add custom validation messages for parameter exceptions - a contributor.

#### Fixes

* [[ref]]([ref]): Fix JSON error response when calling `error!` with non-Strings - a contributor.
* [[ref]]([ref]): Fix `given` with nested params not returning correct declared params - a contributor.
* [[ref]]([ref]): Don't fail even if invalid type value is passed to default validator - a contributor.
* [[ref]]([ref]): Fix `Allow` header including `OPTIONS` when `do_not_route_options!` is active - a contributor.
* [[ref]]([ref]): Fix `param` versioning with a custom parameter - a contributor.
* [[ref]]([ref]): Fix specs circular dependency - a contributor.
* [[ref]]([ref]): Fix 500 error for xml format when method is not allowed - a contributor.
* [[ref]]([ref]): Fix using JSON and Array[JSON] as groups when parameter is optional - a contributor.

### 0.14.0 (2015/12/07)

#### Features

* [[ref]]([ref]): Provide array index context in errors - a contributor.
* [[ref]]([ref]): Allow multiple `before_each` blocks - a contributor.
* [[ref]]([ref]): Bypass formatting for statuses with no entity-body - a contributor.
* [[ref]]([ref]): Allow parameters with more than one type - a contributor.
* [[ref]]([ref]): Allow all RFC6838 valid characters in header vendor - a contributor.
* [[ref]]([ref]): Allow dashes and periods in header vendor - a contributor.
* [[ref]]([ref]): Convenience wrapper `type: File` for validating multipart file parameters - a contributor.
* [[ref]]([ref]): Refactor and extend coercion and type validation system - a contributor.
* [[ref]]([ref]): First-class `JSON` parameter type - a contributor.
* [[ref]]([ref]): Custom parameter coercion using `coerce_with` - a contributor.

#### Fixes

* [[ref]]([ref]): Redirect as plain text with message - a contributor.
* [[ref]]([ref]): Use formatters for custom vendored content types - a contributor.
* [[ref]]([ref]): Fixed `no implicit conversion of Symbol into Integer` with nested `values` validation - a contributor.
* [[ref]]([ref]): Fixes boolean declaration in an external file - a contributor.
* [[ref]]([ref]): Makes #declared unavailable to before filters - a contributor.
* [[ref]]([ref]): Fix regression which broke identical endpoints with different versions - a contributor.
* [[ref]]([ref]): Memoize Virtus attribute and fix memory leak - a contributor.
* [[ref]]([ref]): Fix: Incorrect media-type `Accept` header now correctly returns 406 with `strict: true` - a contributor.
* [[ref]]([ref]): Raise a warning when `desc` is called with options hash and block - a contributor.

### 0.13.0 (2015/8/10)

#### Features

* [[ref]]([ref]): Added support for custom parameter types - a contributor.
* [[ref]]([ref]): Adds `given` to DSL::Parameters, allowing for dependent params - a contributor.
* [[ref]]([ref]): Add public `Grape::Exception::ValidationErrors#full_messages` - a contributor.
* [[ref]]([ref]): Added `stream` method to take advantage of `Rack::Chunked` - a contributor.
* [[ref]]([ref]): Added `ActiveSupport::Notifications` instrumentation - a contributor.

#### Fixes

* [[ref]]([ref]): Fix: `Grape::Exceptions::ValidationErrors` will include headers set by `header` - a contributor.
* [[ref]]([ref]): Avoid dup-ing the `String` class when used in inherited params - a contributor.
* [[ref]]([ref]): Fix coercion of complex arrays - a contributor.
* [[ref]]([ref]): Do not convert `Rack::Response` to `Rack::Response` in middleware - a contributor.
* [[ref]]([ref]): Only dup `InheritableValues`, remove support for `deep_dup` - a contributor.
* [[ref]]([ref]): Reset `description[:params]` when resetting validations - a contributor.
* [[ref]]([ref]): Support ActiveSupport 3.x by explicitly requiring `Hash#except` - a contributor.
* [[ref]]([ref]): Fix coercion on booleans - a contributor.

### 0.12.0 (2015/6/18)

#### Features

* [[ref]]([ref]): Added support for coercion to Set or Set[Other] - a contributor a contributor.
* [[ref]]([ref]): Grape is now eager-loaded - a contributor.
* [[ref]]([ref]): Support `present` with `Grape::Presenters::Presenter`  - a contributor.
* [[ref]]([ref]): Added `error!` to `rescue_from` blocks - a contributor.
* [[ref]]([ref]): Status method can now accept one of Rack::Utils status code symbols (:ok, :found, :bad_request, etc.) - a contributor.
* [[ref]]([ref]): Status method now raises error when called with invalid status code - a contributor.
* [[ref]]([ref]): Regexp validator now supports `allow_blank`, `nil` value behavior changed - a contributor.
* [[ref]]([ref]): The `default` attribute with `false` value is documented now - a contributor.
* [[ref]]([ref]): Added `file` method, explicitly setting a file-like response object - a contributor.

#### Fixes

* [[ref]]([ref]): Fixed optional Array params default to Hash - a contributor.
* [[ref]]([ref]): Fixed duplicate identical endpoints - a contributor.
* [[ref]]([ref]): Fixed default params processing for optional groups - a contributor.
* [[ref]]([ref]): Fixed forced presence for optional params when based on a reused entity that was also required in another context - a contributor.
* [[ref]]([ref]): Fixed calling endpoint with specified format with format in its path - a contributor.
* [[ref]]([ref]): Fixed the Grape::Middleware::Globals - a contributor.
* [[ref]]([ref]): Fixed `allow_blank: false` with a Boolean value of `false` - a contributor.
* [[ref]]([ref]): Fixes unexpected behavior with `present` and an object that responds to `merge` but isn't a Hash - a contributor.
* [[ref]]([ref]): Fixed `undefined method stringify_keys` with nested mutual exclusive params - a contributor.

### 0.11.0 (2015/2/23)

* [[ref]]([ref]): Fixed `toplevel constant DateTime referenced by Virtus::Attribute::DateTime` - a contributor.
* [[ref]]([ref]): Added `DateTime/Date/Numeric/Boolean` type support `allow_blank` - a contributor.
* [[ref]]([ref]): Fixed `Grape::Middleware::Base#response` - a contributor.
* [[ref]]([ref]): Added support for Rack 1.6.0, which parses requests larger than 128KB - a contributor.
* [[ref]]([ref]): Call to `declared(params)` now returns a `Hashie::Mash` - a contributor.
* [[ref]]([ref]): The `route_info` value is no longer included in `params` Hash - a contributor.
* [[ref]]([ref]): Fixed `Grape::Validations::ValuesValidator` support for `Range` type - a contributor.
* [[ref]]([ref]): Fix: callbacks defined in a version block are only called for the routes defined in that block - a contributor.
* [[ref]]([ref]): Group of parameters made to require an explicit type of Hash or Array - a contributor.
* [[ref]]([ref]): Extended the `:using` feature for param documentation to `optional` fields - a contributor.
* [[ref]]([ref]): Fix: invalid body parse errors are not rescued by handlers - a contributor.
* [[ref]]([ref]): Fix: Invalid accept headers are not processed by rescue handlers - a contributor.
* [[ref]]([ref]): Fix: Invalid accept headers cause internal processing errors (500) when http_codes are defined - a contributor.
* [[ref]]([ref]): Use HTTPS for rubygems.org - a contributor.

### 0.10.1 (2014/12/28)

* [[ref]]([ref]), [[ref]]([ref]), [[ref]]([ref]): Fixed `version`, `prefix`, and other settings being overridden or changing scope when mounting API - a contributor.
* [[ref]]([ref]): Fixed `declared(params, include_missing: false)` now returning attributes with `nil` and `false` values - a contributor.

### 0.10.0 (2014/12/19)

* [[ref]]([ref]), [[ref]]([ref]): Added `all_or_none_of` parameter validator - a contributor, a contributor.
* [[ref]]([ref]): Extended `mutually_exclusive`, `exactly_one_of`, `at_least_one_of` to work inside any kind of group: `requires` or `optional`, `Hash` or `Array` - a contributor.
* [[ref]]([ref]): Added `allow_blank` parameter validator to validate non-empty strings - a contributor.
* [[ref]]([ref]): Removed `atom+xml`, `rss+xml`, and `jsonapi` content-types - a contributor.
* [[ref]]([ref]): Added `:binary, application/octet-stream` content-type - a contributor.
* [[ref]]([ref]): Changed `desc` can now be used with a block syntax - a contributor.
* [[ref]]([ref]): Fixed using `values` with a `default` proc - a contributor.
* [[ref]]([ref]): Fixed custom validators with required `Hash`, `Array` types - a contributor.
* [[ref]]([ref]): Fixed `present` to not overwrite the previously added contents of the response body whebn called more than once - a contributor.
* [[ref]]([ref]): Removed automatic `(.:format)` suffix on paths if you're using only one format (e.g., with `format :json`, `/path` will respond with JSON but `/path.xml` will be a 404) - a contributor.
* [[ref]]([ref]): Added ability to filter out missing params if params is a nested hash with `declared(params, include_missing: false)` - a contributor.
* [[ref]]([ref]): Allowed both `desc` and `description` in the params DSL - a contributor.
* [[ref]]([ref]): Fixed passing string value when hash is expected in params - a contributor.
* [[ref]]([ref]): Validate array params against list of acceptable values - a contributor.
* [[ref]]([ref]): Routing methods dsl refactored to get rid of explicit `paths` parameter - a contributor.
* [[ref]]([ref]): Find `coerce_type` for `Array` when not specified - a contributor.
* [[ref]]([ref]): Invoking `body false` will return `204 No Content` - a contributor.
* [[ref]]([ref]): Only evaluate permitted parameter `values` and `default` lazily on each request when declared as a proc - a contributor.
* [[ref]]([ref]): Fixed `OPTIONS` method returning 404 when combined with `prefix` - a contributor.
* [[ref]]([ref]): Fixed unsupported methods returning 404 instead of 405 when combined with `prefix` - a contributor.

### 0.9.0 (2014/8/27)

#### Features

* [[ref]]([ref]): Added `at_least_one_of` parameter validator - a contributor.
* [[ref]]([ref]): `error!` sets `status` for `Endpoint` too - a contributor.
* [[ref]]([ref]): Added support for Auth-Middleware extension - a contributor.
* [[ref]]([ref]): Removed `Grape::Middleware::Auth::Basic` - a contributor.
* [[ref]]([ref]): Removed `Grape::Middleware::Auth::Digest` - a contributor.
* [[ref]]([ref]): Removed `Grape::Middleware::Auth::OAuth2` - a contributor.
* [[ref]]([ref]): Allow passing options hash to a custom validator - a contributor.
* [[ref]]([ref]): Calling `content-type` will now return the current content-type - a contributor.
* [[ref]]([ref]): Errors can now be presented with a `Grape::Entity` class - a contributor.

#### Fixes

* [[ref]]([ref]): Fix: `mutually_exclusive` and `exactly_one_of` validation error messages now label parameters as strings, consistently with `requires` and `optional` - a contributor.

### 0.8.0 (2014/7/10)

#### Features

* [[ref]]([ref]): Added support for blocks with reusable params - a contributor.
* [[ref]]([ref]): Added support for `exactly_one_of` parameter validation - a contributor.
* [[ref]]([ref]): Added support for `mutually_exclusive` parameters - a contributor.
* [[ref]]([ref]): Running tests on Ruby 2.1.1, Rubinius 2.1 and 2.2, Ruby and JRuby HEAD - a contributor.
* [[ref]]([ref]): Adds `Grape::Endpoint.before_each` to allow easy helper stubbing - a contributor.
* [[ref]]([ref]): Avoid requiring non-existent fields when using Grape::Entity documentation - a contributor.

#### Fixes

* [[ref]]([ref]): Allow required param with predefined set of values to be nil inside optional group - a contributor.
* [[ref]]([ref]): The `rescue_from` keyword now properly defaults to rescuing subclasses of exceptions - a contributor.
* [[ref]]([ref]): Params with `nil` value are now refused by `RegexpValidator` - a contributor.
* [[ref]]([ref]): Fixed performance issue with requests carrying a large payload - a contributor.
* [[ref]]([ref]): Convert specs to RSpec 3 syntax with Transpec - a contributor.
* [[ref]]([ref]): `Grape::Endpoint#present` causes ActiveRecord to make an extra query during entity's detection - a contributor.

### 0.7.0 (2014/4/2)

#### Features

* [[ref]]([ref]): Support lambda-based values for params - a contributor.
* [[ref]]([ref]): Support lambda-based default values for params - a contributor.
* [[ref]]([ref]): Added `required` option for OAuth2 middleware - a contributor.
* [[ref]]([ref]): Use `default_error_status` to specify the default status code returned from `error!` - a contributor.
* [[ref]]([ref]): The default status code returned from `error!` has been changed from 403 to 500 - a contributor.
* [[ref]]([ref]): Allowed specifying headers in `error!` - a contributor.
* [[ref]]([ref]): The `before_validation` callback is now a distinct one - a contributor.
* [[ref]]([ref]): Added ability to restrict `declared(params)` to the local endpoint with `include_parent_namespaces: false` - a contributor.
* [[ref]]([ref]): Helpers are now available to auth middleware, executing in the context of the endpoint - a contributor.
* [[ref]]([ref]): Ruby 2.1.0 is now supported - a contributor.
* [[ref]]([ref]): The `rescue_from` keyword now handles subclasses of exceptions by default - a contributor.
* [[ref]]([ref]): Added `type` (`Array` or `Hash`) support to `requires`, `optional` and `group` - a contributor.
* [[ref]]([ref]): Added possibility to define reusable params - a contributor.
* [[ref]]([ref]): Use `Grape::Entity` documentation to define required and optional parameters with `requires using:` - a contributor.
* [[ref]]([ref]): Added `documentation` support to `requires`, `optional` and `group` parameters - a contributor.

#### Fixes

* [[ref]]([ref]): Don't use an `Entity` constant that is available in the namespace as presenter - a contributor.
* [[ref]]([ref]): Fix issue where endpoint param of type `Integer` cannot set values array - a contributor.
* [[ref]]([ref]): Do not repeat the same validation error messages - a contributor.
* [[ref]]([ref]): Allow parameters, such as content encoding, in `content_type` - a contributor.
* [[ref]]([ref]): Don't allow to have nil value when a param is required and has a list of allowed values - a contributor.
* [[ref]]([ref]): Fixed `ParamsScope#params` for parameters nested inside arrays - a contributor.
* [[ref]]([ref]): Dry'ed up options and headers logic, allow headers to be passed to OPTIONS requests - a contributor.
* [[ref]]([ref]): Skip entity auto-detection when explicitly passed - a contributor.
* [[ref]]([ref]): Calling declared(params) from child namespace fails to include parent namespace defined params - a contributor.
* [[ref]]([ref]): Don't create `Grape::Request` multiple times - a contributor.
* [[ref]]([ref]): Fixed default values for grouped params - a contributor.
* [[ref]]([ref]): Fixed handling of invalid version headers to return 406 if a header cannot be parsed - a contributor.
* [[ref]]([ref]): Pass `content_types` option to `Grape::Middleware::Error` to fix the content-type header for custom formats - a contributor.
* [[ref]]([ref]): Fix after boot thread-safety issue - a contributor.
* [[ref]]([ref]): Fix oauth2 middleware compatibility with [draft-ietf-oauth-v2-31](http://tools.ietf.org/html/draft-ietf-oauth-v2-31) spec - a contributor.
* [[ref]]([ref]): Fixed group keyword was not working with type parameter - a contributor.

### 0.6.1 (2013/10/19)

#### Features

* [[ref]]([ref]): Added support for the `:jsonapi`, `application/vnd.api+json` media type registered at http://jsonapi.org - a contributor.
* [[ref]]([ref]): Added parameter validator for a list of allowed values - a contributor.
* [[ref]]([ref]): Upgraded to Virtus 1.0 - a contributor.

#### Fixes

* [[ref]]([ref]): Fixed `default_error_formatter` which takes a format symbol - a contributor.

#### Development

* Implemented Rubocop, a Ruby code static code analyzer - a contributor.

### 0.6.0 (2013/9/16)

#### Features

* Grape is no longer tested against Ruby 1.8.7 - a contributor.
* [[ref]]([ref]): Enable incrementally building on top of a previous API version - a contributor.
* [[ref]]([ref]): API `version` can now take an array of multiple versions - a contributor.
* [[ref]]([ref]): Added `:en` as fallback locale for I18n - a contributor.
* [[ref]]([ref]): Adding POST style parameters for DELETE requests - a contributor.
* [[ref]]([ref]): Added option to pass an exception handler lambda as an argument to `rescue_from` - a contributor.
* [[ref]]([ref]): Let `requires` and `optional` take blocks that initialize new scopes - a contributor.
* [[ref]]([ref]): Added `with` as a hash option to specify handlers for `rescue_from` and `error_formatter` - a contributor.
* [[ref]]([ref]), [[ref]]([ref]): Validation errors are now collected and `Grape::Exceptions::ValidationErrors` is raised - a contributor.

#### Fixes

* [[ref]]([ref]): Removes memoization from `Grape::Request` params to prevent middleware from freezing parameter values before `Formatter` can get them - a contributor.

### 0.5.0 (2013/6/14)

#### Features

* [[ref]]([ref]): Added `parser :type, nil` which disables input parsing for a given content-type - a contributor.
* [[ref]]([ref]): Added `cascade false` option at API level to remove the `X-Cascade: true` header from the API response - a contributor.
* [[ref]]([ref]): Extracted headers and params from `Endpoint` to `Grape::Request` - a contributor.
* [[ref]]([ref]): Added `route_param`, syntax sugar for quick declaration of route parameters - a contributor.
* [[ref]]([ref]): Added default value for an `optional` parameter - a contributor.
* [[ref]]([ref]): Added support for versioning using the `Accept-Version` header - a contributor.
* [[ref]]([ref]): Specifying `default_format` will also set the default POST/PUT data parser to the given format - a contributor.
* [[ref]]([ref]): Present with multiple entities using an optional Symbol - a contributor.

#### Fixes

* [[ref]]([ref]): Fix: stop rescuing all exceptions during formatting - a contributor.
* [[ref]]([ref]): Fix: `Formatter#read_body_input` when transfer encoding is chunked - a contributor.
* [[ref]]([ref]): Fix: handling non-hash body params - a contributor.
* [[ref]]([ref]): Fix: path version no longer overwrites a `version` parameter - a contributor.
* [[ref]]([ref]): Fix: specifying `content_type` will also override the selection of the data formatter - a contributor.
* [[ref]]([ref]): Fix: Mounted APIs aren't inheriting settings (including `before` and `after` filters) - a contributor.
* [[ref]]([ref]): Fix: Goliath passes request header keys as symbols not strings - a contributor.
* [[ref]]([ref]): Fix: Rails 4 does not rewind input, causes POSTed data to be empty - a contributor.
* [[ref]]([ref]): Fix: `Grape::Endpoint#declared` now correctly handles nested params (ie. declared with `group`) - a contributor.
* [[ref]]([ref]): Fix: `declared(params)` breaks when `params` contains array - a contributor.

### 0.4.1 (2013/4/1)

* [[ref]]([ref]): Fix: throwing an `:error` inside a middleware doesn't respect the `format` settings - a contributor.

### 0.4.0 (2013/3/17)

* [[ref]]([ref]): Fix: presenting collections other than `Array` (eg. `ActiveRecord::Relation`) - a contributor.
* [[ref]]([ref]): Fix: using `Rack::JSONP` with `Grape::Entity` responses - a contributor.
* [[ref]]([ref]): Grape will accept any valid JSON as PUT or POST, including strings, symbols and arrays - a contributor, a contributor.
* [[ref]]([ref]): JSON format APIs always return valid JSON, eg. strings are now returned as `"string"` and no longer `string` - a contributor.
* Raw body input from POST and PUT requests (`env['rack.input'].read`) is now available in `api.request.input` - a contributor.
* Parsed body input from POST and PUT requests is now available in `api.request.body` - a contributor.
* [[ref]]([ref]): Fix: return `Content-Type: text/plain` with error 405 - a contributor, a contributor.
* [[ref]]([ref]): Grape now requires Rack 1.3.0 or newer - a contributor.
* [[ref]]([ref]): API `namespace` now supports `requirements` - a contributor.
* [[ref]]([ref]): Revert to standard Ruby logger formatter, `require active_support/all` if you want old behavior - a contributor, a contributor.
* Fix: `undefined method 'call' for nil:NilClass` for an API method implementation without a block, now returns an empty string - a contributor.

### 0.3.2 (2013/2/28)

* [[ref]]([ref]): Relax dependency constraint on Hashie - a contributor.

### 0.3.1 (2013/2/25)

* [[ref]]([ref]): Compatibility with Ruby 2.0 - a contributor.

### 0.3.0 (2013/02/21)

* [[ref]]([ref]): Extracted `Grape::Entity` into a [grape-entity](https://github.com/agileanimal/grape-entity) gem - a contributor.
* [[ref]]([ref]), [[ref]]([ref]): Added `:cascade` option to `version` to allow disabling of rack/mount cascade behavior - a contributor.
* [[ref]]([ref]): Added support for validation of arrays in `params` - a contributor.
* [[ref]]([ref]): Added I18n support for all Grape exceptions - a contributor.
* [[ref]]([ref]): Added XML support to the entity presenter - a contributor, a contributor.
* [[ref]]([ref]): Added instructions for Grape API reloading in Rails - a contributor, a contributor.
* [[ref]]([ref]): Added `headers` that returns a hash of parsed HTTP request headers - a contributor.
* [[ref]]([ref]): `Grape::Exceptions::Validation` now contains full nested parameter names - a contributor.
* [[ref]]([ref]): API version can now be specified as both String and Symbol - a contributor.
* [[ref]]([ref]): When you add a `GET` route for a resource, a route for the `HEAD` method will also be added automatically. You can disable this behavior with `do_not_route_head!` - a contributor.
* Added `do_not_route_options!`, which disables the automatic creation of the `OPTIONS` route - a contributor.
* [[ref]]([ref]): An XML format API will return an error instead of returning a string representation of the response if the latter cannot be converted to XML - a contributor.
* A formatter that raises an exception will cause the API to return a 500 error - a contributor.
* [[ref]]([ref]): When returning a 406 status, Grape will include the requested format or content-type in the response body - a contributor.
* [[ref]]([ref]): Fix: mounting of a Grape API onto a path - a contributor.
* [[ref]]([ref]): Fix: request body parameters from a `PATCH` request not available in `params` - a contributor.

### 0.2.6 (2013/01/11)

* Fix: support content-type with character set when parsing POST and PUT input - a contributor.
* Fix: CVE-2013-0175, multi_xml parse vulnerability, require multi_xml 0.5.2 - a contributor.

### 0.2.5 (2013/01/10)

* Added support for custom parsers via `parser`, in addition to built-in multipart, JSON and XML parsers - a contributor.
* Removed `body_params`, data sent via a POST or PUT with a supported content-type is merged into `params` - a contributor.
* Setting `format` will automatically remove other content-types by calling `content_type` - a contributor.
* Setting `content_type` will prevent any input data other than the matching content-type or any Rack-supported form and parseable media types (`application/x-www-form-urlencoded`, `multipart/form-data`, `multipart/related` and `multipart/mixed`) from being parsed - a contributor.
* [[ref]]([ref]): Fix: presenting arrays of objects via `represent` or when auto-detecting an `Entity` constant in the objects being presented - a contributor.
* [[ref]]([ref]): Added i18n support for validation error messages - a contributor.

### 0.2.4 (2013/01/06)

* [[ref]]([ref]): Added `default_error_formatter` - a contributor.
* [[ref]]([ref]): Setting `format` will automatically set `default_error_formatter` - a contributor.
* [[ref]]([ref]): Storing original API source block in endpoint's `source` attribute - a contributor.
* [[ref]]([ref]): Added options to `cookies.delete`, enables passing a path - a contributor.
* [[ref]]([ref]): The value of `env['PATH_INFO']` is no longer altered with `path` versioning - a contributor.
* [[ref]]([ref]): Fix: ArgumentError with default error formatter - a contributor.
* [[ref]]([ref]): Fix: subsequent calls to `body_params` would fail due to IO read - a contributor.
* [[ref]]([ref]): Fix: symbol memory leak in cookie and formatter middleware - a contributor.
* [[ref]]([ref]): Fix `Grape::API.routes` to include mounted api routes - a contributor.
* [[ref]]([ref]): Fix: removed redundant `autoload` entries - a contributor.
* [[ref]]([ref]): Fix: MultiJson deprecated methods warnings - a contributor.
* [[ref]]([ref]): Fix: header-based versioning with use of `prefix` - a contributor, a contributor.
* [[ref]]([ref]): Fix: grouped parameters mangled in `route_params` hash - a contributor, a contributor.
* [[ref]]([ref]): Fix: `present x, :with => Entity` returns class references with `format :json` - a contributor.
* [[ref]]([ref]): Fix: root requests don't work with `prefix` - a contributor.

### 0.2.3 (2012/12/24)

* [[ref]]([ref]): Using `content_type` will remove all default content-types - a contributor.
* [[ref]]([ref]): Fix: Moved `ValidationError` into `Grape::Exceptions` - a contributor.
* [[ref]]([ref]): Fix: `LocalJumpError` will not be raised when using explict return in API methods - a contributor.
* [[ref]]([ref]): Fix Path-based versioning not recognizing `/` route - a contributor.
* [[ref]]([ref]): Disabled formatting via `serializable_hash` and added support for `format :serializable_hash` - a contributor.
* [[ref]]([ref]): Added a DSL to declare `formatter` in API settings - a contributor.
* [[ref]]([ref]): Added a DSL to declare `error_formatter` in API settings - a contributor.
* [[ref]]([ref]): Removed `error_format` from API settings, now matches request format - a contributor.
* [[ref]]([ref]): The default error format for XML is now `error/message` instead of `hash/error` - a contributor.
* [[ref]]([ref]): Pass `env` into formatters to enable templating - a contributor.

### 0.2.2 (2012/12/10)

#### Features

* [[ref]]([ref]), [[ref]]([ref]), [[ref]]([ref]): Added coercion and validations support to `params` DSL - a contributor, a contributor, a contributor.
* [[ref]]([ref]): Added ability to declare shared `params` at `namespace` level - a contributor.
* [[ref]]([ref]): Added a DSL for creating entities via mixin - a contributor.
* [[ref]]([ref]): Define API response format from a query string `format` parameter, if specified - a contributor.
* Adds Endpoint#declared to easily filter out unexpected params - a contributor.

#### Fixes

* [[ref]]([ref]): Fix: API `version` returns last version set - a contributor.
* [[ref]]([ref]): Fix: permanent redirect status should be `301`, was `304` - a contributor.
* [[ref]]([ref]): Fix: custom validations are no longer triggered when optional and parameter is not present - a contributor.
* [[ref]]([ref]): Fix: `Endpoint#body_params` causing undefined method 'size' - a contributor.
* [[ref]]([ref]): Fix: Corrected parsing of empty JSON body on POST/PUT - a contributor.
* [[ref]]([ref]): Fix: Corrected JSON serialization of nested hashes containing `Grape::Entity` instances - a contributor.
* [[ref]]([ref]): Added a check to `Entity#serializable_hash` that verifies an entity exists on an object - a contributor.
* [[ref]]([ref]): `Entity#serializable_hash` must also check if attribute is generated by a user supplied block - a contributor.
* [[ref]]([ref]): Resources that don't respond to a requested HTTP method return 405 (Method Not Allowed) instead of 404 (Not Found) - a contributor.

### 0.2.1 (2012/7/11)

* [[ref]]([ref]): Fix: helpers allow multiple calls with modules and blocks - a contributor.
* [[ref]]([ref]): Fix: multi-method routes append '(.:format)' only once - a contributor.
* [[ref]]([ref]), [[ref]]([ref]): Added support to `GET` request bodies as parameters - a contributor.
* [[ref]]([ref]): Added support for API versioning based on a request parameter - a contributor.
* [[ref]]([ref]): Fix: Formatter can parse symbol keys in the headers hash - a contributor.
* [[ref]]([ref]): Silence multi_json deprecation warnings - a contributor.
* [[ref]]([ref]): Added support for `redirect`, including permanent and temporary - a contributor.
* [[ref]]([ref]): Added `:requirements` to routes, allowing to use reserved characters in paths - a contributor.
* [[ref]]([ref]): Added support for adding formatters to entities - a contributor.
* [[ref]]([ref]): Added ability to include documentation in entities - a contributor.
* [[ref]]([ref]): `HEAD` requests no longer return a body - a contributor.
* [[ref]]([ref]): Allow overriding `Content-Type` - a contributor.

### 0.2.0 (2012/3/28)

* Added support for inheriting exposures from entities - a contributor.
* Extended formatting with `default_format` - a contributor.
* Added support for cookies - a contributor.
* Added support for declaring additional content-types - a contributor.
* Added support for HTTP PATCH - a contributor.
* Added support for describing, documenting and reflecting APIs - a contributor.
* Added support for anchoring and vendoring - a contributor.
* Added support for HTTP OPTIONS - a contributor.
* Added support for silencing logger - a contributor.
* Added support for helper modules - a contributor.
* Added support for Accept header-based versioning - a contributor, a contributor.
* Added support for mounting APIs and other Rack applications within APIs - a contributor.
* Added entities, multiple object representations - a contributor.
* Added ability to handle XML in the incoming request body - a contributor.
* Added support for a configurable logger - a contributor.
* Added support for before and after filters - a contributor.
* Extended `rescue_from`, which can now take a block - a contributor.

### 0.1.5 (2011/6/14)

* Extended exception handling to all exceptions - a contributor.
* Added support for returning JSON objects from within error blocks - a contributor.
* Added support for handling incoming JSON in body - a contributor.
* Added support for HTTP digest authentication - a contributor.

### 0.1.4 (2011/4/8)

* Allow multiple definitions of the same endpoint under multiple versions - a contributor.
* Added support for multipart URL parameters - a contributor.
* Added support for custom formatters - a contributor.

### 0.1.3 (2011/1/10)

* Added support for JSON format in route matching - a contributor.
* Added suport for custom middleware - a contributor.

### 0.1.1 (2010/11/14)

* Endpoints properly reset between each request - a contributor.

### 0.1.0 (2010/11/13)

* Initial public release - a contributor.
