# SoccerProject.com — Keycloak themes

Three themes under one provider (`soccerproject`), built for **Keycloak 26.8.2**
(the version the `Dockerfile` pins):

| Theme | What it skins |
|---|---|
| `login` | sign-in, register, reset password, OTP — every auth page |
| `account` | the account console (`keycloak.v3`: CSS branding plus a four-key bundle) |
| `email` | the transactional HTML emails |

## The design comes from the landing page

`login` was rebuilt for
[reesing322/soccerproject-frontend#725](https://github.com/reesing322/soccerproject-frontend/issues/725):
the auth pages have to read as the next click of the public landing page, not as
a redirect to a different application. So the design is not "a themed Keycloak" —
it is the landing page's own composition, palette and type:

| Here | Source of truth in `soccerproject-front` |
|---|---|
| `--sp-*` colour tokens | `src/pages/landing/tokens.ts` (pinned hexes) |
| type scale, pills, 8px cards | `src/styles/landing.css` |
| masthead and footer | `src/components/AppShell.tsx` (`LandingShell`) |
| the puppet mark | `public/puppet-white.png`, byte-identical |

When the landing page's handoff changes, change it there first and mirror it in
`themes/soccerproject/login/resources/css/sp-login.v11.css`. Do not tune those
values by eye.

**No dark mode, and no theme toggle.** The landing page pins its palette and
deliberately renders no theme control, because it is shown to people who have
never chosen one; these pages are the same pre-auth journey and follow the same
rule. A visitor who pressed a gold button on a navy gradient must not land on a
differently-coloured page.

The `email` theme is the exception: it is read inside the recipient's mail
client, not on our pages, and several clients recolour messages in dark mode on
their own. So `email/html/template.ftl` declares `color-scheme: light dark` and
ships its own `prefers-color-scheme: dark` block (Apple Mail, iOS Mail). Keep
it, and check the header, button and links in both schemes when you change that
file (theme#22).

The email layout is not the login pages' navy one: it is the backend's own mail
layout (`EMailMessageEventUtilities.htmlDocument` in soccerproject-backend), so
an account mail and a match report look like one sender (theme#14). Same
heritage tokens, blue header, card, button and footer chrome. Change one, change
the other. Where they differ on purpose: the dark-mode block above; the footer
always shows its why-line and privacy link (the backend shows the why-line only
on opt-out mail and drops the privacy link when its URL is unset); and an
MSO-only 600px wrapper, since Word-based Outlook ignores `max-width`.

## Only seven templates are forked

`login.ftl`, `register.ftl` and `login-reset-password.ftl` — the last one only
because the base page renders its instruction *below* the submit button it is
meant to introduce (frontend#736) — `login-verify-email.ftl`, only to add two
lines: close the stale tab (theme#12), and a "Start again" link for a mistyped
address (theme#36: Keycloak's restart-flow URL, because the address cannot be
changed on that page and the account console stays blocked until it is
verified); and `info.ftl`, `login-page-expired.ftl` (theme#24) and
`error.ftl` (theme#40). Those three are where a verify-email link ends when it
is opened in a second browser (iOS Mail → Safari) or opened again after use:
Keycloak cannot resume the sign-up there, and the stock pages offer only
"« Back to Application", "Action expired" or links that restart Keycloak's own
login. The forks put one primary button into the app on all three: the
client's `baseUrl`, or this environment's own site (the masthead link,
`spAppUrl` in `template.ftl`) when the client has none or is one of
Keycloak's own (`spSystemClient`: `account`, `account-console`, … — a flow
that came in without a `client_id` runs on the account console, whose
`baseUrl` is the Keycloak account page, theme#62) — and the realm config
sets none on `soccerproject-frontend`, which is why the page-expired and
email-verified pages had nothing to click (theme#40). On the email-verified page (fresh or already
verified) that button carries `verified=1` (theme#29), so the app's landing page can tell this visitor from a
cold one. `info.ftl` recognises the email-verified case by comparing
`message.summary` with `msg("emailVerifiedMessage")` (the bean carries no key),
and its title comes through `template.ftl`'s `spTitle`, which outranks
Keycloak's `messageHeader`. `template.ftl` resolves a key-shaped
`messageHeader` through `msg()`, as the stock pages do: after required actions
Keycloak passes the bare key `accountUpdatedTitle`, not formatted text.

A sign-up finished in another browser (verify link, then "Choose a password")
ends on Keycloak's "Account updated", logged out: Keycloak sets
`END_AFTER_REQUIRED_ACTIONS` there on purpose, and the theme cannot log anyone
in (theme#62). `info.ftl` gives that page "Your account is ready", "log in to
continue" and one Log in button into the app with `verified=1`, also when
Keycloak sets `skipLink`; this branch ignores `pageRedirectUri`, which is the
app logged out with no hint. `error.ftl` has three more cases: the sign-up tab
reloaded after the link was used elsewhere (`cookieNotFoundMessage`, or
`invalidCodeMessage` while the tab still has its auth-session cookie, theme#60)
gets its own title and text; and under the "Action expired" errors,
"Link no longer valid? Get a new link" goes to Keycloak's reset-credentials URL
(theme#63). Keycloak puts a `client_id` on that URL only when there is an auth
session; without one, or with one of Keycloak's own clients, the reset would
run on the account client and end logged in on its account console. So the
link names the page's client, or the app's (`spAppClientId` in
`login/theme.properties`) when the page's client is one of Keycloak's own or
missing. With a live auth session Keycloak shows an expired link on the login
form instead, where "Forgot password?" is the way to a new one.

The forked base pages are pinned to Keycloak 26.8.2 (unchanged upstream since 26.7.1): re-diff each against
upstream on every Keycloak bump, because a bump will not update them. Every other auth page is Keycloak's own base
template, picking up this design through the `properties.kc*Class` hooks that
`login/theme.properties` maps onto our class names. That is the supported
theming mechanism, and it means a Keycloak upgrade cannot leave a page we forgot
to fork rendering unstyled.

One macro file is forked as well: `password-commons.ftl`, whose "sign out from
other devices" checkbox the base update-password page draws even when a new
account chooses its first password (theme#43). It is hidden only when
Keycloak's own warning on that page is `updatePasswordMessage`, which it shows
when UPDATE_PASSWORD sits on the user, as sign-up leaves it; a reset or a
change from the account console keeps it.

The verify-email page keeps its resend link disabled while Keycloak's resend
cooldown runs (theme#43). `spVerifyResendCooldown` in `login/theme.properties`
has to match the realm's VERIFY_EMAIL "Cooldown Between Email Resend".

The password rules (`spPasswordRules` in `template.ftl`, on register and
on the choose-password page) tick as the visitor types, and a submit that
would break one stops in the browser with Keycloak's own message for that
rule (theme#41). Keycloak would wipe both fields and, because it compares the
two before the policy, report a short password as "Passwords don't match".
The checks mirror the policy kinds the `passwordPolicies` bean carries;
history and blacklist stay server-only. Every form in the card also shows a
spinner on its pressed button and takes no second submit.

With "Verify email" on, Keycloak leaves the password off the register form and
asks for it after the mail link, so until that click the account exists
without one (theme#38, #39). The register form says so above its button when
it has no password field, as do the verify-email page and the mail. Signing up
again then fails as "taken" and logging in as "invalid"; under exactly those
errors (matched on the formatted `invalidUserMessage`, `emailExistsMessage`,
`usernameExistsMessage`) both pages link to Keycloak's reset-credentials flow,
which mails a link to an account with no password too. It needs
`resetPasswordAllowed` on the realm.

That link does **not** mark the address verified (theme#52). In 26.7.1 the
call sits in `ResetCredentialEmail.action()`, which a mail link never reaches,
and 26.8.0 removed it on purpose: only an explicit email verification marks an
address verified. So after the reset link `VERIFY_EMAIL` sends one more mail,
and only its link leads to "Choose a password". The reset page (under its
button) and the reset mail say so, in words that fit both a forgotten password
and none at all.

Every control is at least 44px on a phone (theme#43). Inline links grow
their hit area with padding and give the space back with a negative margin,
so text does not move. Check a new control at 375px wide.

`idp-commons.ftl` holds what the two forked sign-in pages share: the identity-provider
buttons (with inline brand marks, since no icon font is loaded) and the "two
ways in" panel.

## Languages

**Nineteen are offered:** `en`, `nl`, `cs`, and since theme#71 `ro`, `sk`, `it`,
`pl`, `lt`, `de`, `hu`, `et`, `bg`, `pt` (European Portuguese), `es`, `fi`,
`el`, `hr`, `tr` and `fr`. The texts of the sixteen newer languages are machine
translated and not reviewed by a speaker. The slogan "Can you manage it?" stays
English. Each follows the game's form of address (informal) in our own strings;
Keycloak's own bundle strings are not re-worded and can be formal.

Two things have to agree for the picker to offer a language:

1. `locales=` in the login, account and email `theme.properties`
2. `supportedLocales` on the realm — `soccerproject-keycloak-config/soccerproject-realm.json`

Each language has three sets of texts:

- **Auth pages:** `login/messages/`, generated (below). The copy of the sixteen
  newer languages is in `tools/login/<code>.properties`.
- **Mails:** `email/messages/messages_<code>.properties`, hand written, with
  every key of `messages_en.properties`: the HTML mails read every sentence from
  there.
- **Account console:** `account/messages/messages_<code>.properties`, hand
  written.

Everything else is Keycloak's own translation, and a key it has not translated
falls back to English. Keycloak 26.8.2 has no bundle at all for `bg` and `et`,
and gaps for several others. Our files fill the gaps for the pages and mails this
realm uses. Features the realm does not use (passkeys, recovery codes,
organizations, wallet credentials, …) can still show English, so fill those
strings before you switch such a feature on. `messages/` holds more login
bundles than are offered; count their gaps against Keycloak's `messages_en`
before you add one.

Greek and Cyrillic render in Manrope (`resources/fonts/` of the login and account
themes, licence beside the files), limited by `unicode-range`.

`login/messages/*.properties` is **generated**. Edit `tools/gen_messages.py` and
re-run it, so a new key cannot land in some locales and not others:

```bash
SP_MESSAGES_DIR=themes/soccerproject/login/messages python3 tools/gen_messages.py
```

The generator refuses an ASCII apostrophe in any value: Keycloak runs every
`msg()` through `java.text.MessageFormat`, which would eat it. Use `’`.

**Dutch says "je", never "u"** — the game does. Keycloak's own Dutch bundle
says "u/uw", so every base key that addresses the reader is re-worded in the
generator's `NL_JE` section, and the generator refuses a formal "u"/"uw" in any
Dutch value. The email theme's `email/messages/messages_nl.properties` (hand
written, not generated) follows the same rule and is kept key for key in step
with its `messages_en.properties`: the HTML mails read every sentence from
there, so a missing key is an English sentence in a Dutch mail. The same goes
for `messages_cs.properties`, which says "ty" like our own Czech login strings:
a key missing there falls back to the realm's default locale, then English.
Czech has no `NL_JE` counterpart yet, so Keycloak's own Czech strings on the
auth pages (and its other mails) still say "vy".

Keycloak's other Dutch mails (execute-actions, e-mail change, security alerts,
…) are re-worded with "je" at the bottom of the Dutch email bundle (theme#34).
Check that file after every edit and after a Keycloak upgrade:

```bash
docker create --name kcjar quay.io/keycloak/keycloak:26.8.2
docker cp kcjar:/opt/keycloak/lib/lib/main/org.keycloak.keycloak-themes-26.8.2.jar /tmp/
docker rm kcjar
python3 tools/check_email_messages.py /tmp/org.keycloak.keycloak-themes-26.8.2.jar
```

Without the jar it checks every locale of `locales=`, email and account, for the
keys and arguments of `messages_en` and for ASCII apostrophes, and the Dutch
email bundle for "u". With the jar it
also fails on a Keycloak Dutch key that says "u" and is not overridden, and on
an override that uses a `{n}` Keycloak does not pass.

**The account is a "manager name"** on every page, not a "username"
(theme#9, theme#16). The realm's `username` attribute keeps `displayName:
${username}`, a key Keycloak defines in every theme, so the admin console still
says "Username" while the login bundle (generated, `MANAGER_NAME`) and the
account bundle (`account/messages/`, hand written) override it to
"Manager name". Both also define `managerName` and `managerUsername`, so a realm
whose user profile points `displayName` at one of those renders the same text.
A locale without these keys falls back to English: Keycloak 26.7.1 resolves a
missing key through the realm's default locale and then `en`
(`LocaleUtil.getParentLocale`), never to the raw key.

It has two sections besides the per-locale copy. `ALIASES` gives a Keycloak key
one of our values in every language — `termsTitle` takes the footer's wording so
the terms page and the link to it agree. `EN_ONLY` overrides Keycloak's own
**English** strings and nothing else: its English bundle is title case in places
("Forgot Your Password?", "Try Another Way") where our copy is sentence case,
but its other bundles are not — the Dutch is already "Bent u uw wachtwoord
vergeten?". Overriding every locale to fix an English fault would replace correct
translations, in each language's own capitalisation conventions, with ours.

## Reviewing a change without a running Keycloak

`tools/render/` renders every page against a mock of Keycloak's model and writes
the HTML to `preview/`, which is **not** committed (see `.gitignore`) — it is
build output, and 70-odd HTML files would churn on every CSS or copy change.
Produce it with the command in `tools/render/README.md`, then open
`preview/index.html`.

Run it after any Keycloak upgrade: it is what catches a macro contract or a
`properties.kc*` hook that moved, and it renders the awkward states as well as
the happy ones — a form redisplayed after a validation error, a realm with no
identity providers, a `login_hint` that is a handle rather than an address.

The register form's fields are **not** listed anywhere in this repo. They come
from the realm's declarative user profile
(`soccerproject-keycloak-config/soccerproject-realm.json`), which `register.ftl`
renders through Keycloak's own `userProfileFormFields` macro. To change which
fields a new manager is asked for, change the realm — and note that
keycloak-config-cli only applies that block when the realm also sets
`attributes.userProfileEnabled`, silently keeping Keycloak's built-in default
profile (username, email, firstName, lastName) when it does not.

`register.ftl` adds two things around those fields (theme#42), neither of
which replaces a realm validator. The manager name shows its rule under the
field, read from the attribute's own `length` validator (and its `pattern`,
when that is the realm's `^[\p{L}\p{N}]+(?: [\p{L}\p{N}]+)*$`: letters and digits, single
spaces between them), so the realm stays the source.
And on submit every text field loses its outer whitespace and any zero-width
or bidi control character, so a pasted address with a trailing space passes
and a name of invisible characters arrives empty. With JS off, or through any
other client, only the realm's validators apply: a realm that asks for first
and last names should give them a `pattern` that rejects those characters.

## Cache busting

Keycloak serves theme resources with a 30-day cache header and the URL does not
change when a file's *content* does. After editing the CSS, rename it
(`sp-login.v11.css` → `v12`) and update `styles=` in that theme’s
`theme.properties`.

The favicons are cache-busted with a `?v=` query instead, because
`template.ftl` writes those URLs itself — bump the four `?v=` in its `<head>`.
Chrome caches a favicon per origin and will otherwise keep serving the old one
long after the bytes on disk changed. The icon set
(`login/resources/img/favicon.ico`, `favicon-16x16.png`, `favicon-32x32.png`,
`apple-touch-icon.png`) is a straight copy of `public/` in
`reesing322/soccerproject-frontend`; when the front end regenerates its icons,
re-copy all four and bump `?v=` in the same pass so the sign-in tab and the app
tab never show two different marks.

The account console carries the same mark from its own copy,
`account/resources/img/favicon.ico`, declared as `favicons.ico` in
`account/theme.properties` — Keycloak resolves theme resources per theme, so
the login theme's copy is not reachable from there. That makes it a *fifth*
file, not a reference to the login theme's four: re-copy it in the same pass
and bump its `?v=` as well. Bumping that `?v=` without re-copying the bytes is
worse than leaving both alone — it hands every cache a fresh URL for the *old*
mark, so the account tab drifts out of step on purpose.
