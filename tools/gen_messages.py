# -*- coding: utf-8 -*-
"""
Generates themes/soccerproject/login/messages/messages_<locale>.properties.

Kept as a script rather than 32 hand-edited files so that adding a KEY is one
edit in one place: forgetting a key in one locale silently falls back to
English, which is exactly the half-translated page the theme is meant to avoid.
Adding a LOCALE is a new entry here plus the code in theme.properties' locales=.

Two families of keys are written in every locale:

  * a handful of BASE keys re-worded in the product's own voice (a Keycloak
    realm says "Sign in to your account"; this one says "Log in" and calls the
    account a club). Everything else Keycloak already translates — every locale
    below has a complete bundle in KC 26.7.1, so those strings are left alone
    rather than re-translated worse.
  * the sp* keys, which only exist here.

Further sets go to some locales only, so the files are deliberately not all
equal: EN_ONLY (en); MANAGER_NAME, VERIFY_OTHER_TAB, VERIFY_WAY_OUT, VERIFY_DEAD_END,
ENV_BANNER, STALE_TAB, SET_PASSWORD, NO_PASSWORD_YET and PASSWORD_RULES (the
locales the theme offers); NL_JE (nl). The partial sets are listed in PARTIAL.

en, nl and cs are written in this file. The other 16 offered locales (theme#71,
machine translated) live in tools/login/<locale>.properties: every key of the
sets above, the two key families for a locale that has no entry in M (bg, et),
and Keycloak's own strings that its bundle for that locale lacks. The
generator refuses bad input there: a locale of locales= without its file, a
line that is not a plain key=value, an empty value, and a key that neither a set
here nor tools/render/keycloak-base-messages_en.properties knows.

Dutch addresses the reader as "je", never "u" (theme#20): the game does, and
the generator refuses a formal "u"/"uw" in any Dutch value.

MessageFormat: Keycloak runs EVERY msg() value through java.text.MessageFormat
(MessageFormatterMethod), which eats single quotes. So no value may contain an
ASCII apostrophe -- the typographic one (U+2019) is used throughout and is
asserted at the bottom of this file.
"""

import io
import os
import re

# Formal address in Dutch: the pronouns "u" and "uw" as whole words. "u" inside
# a word ("uur", "Duits") or an abbreviation ("a.u.b.") does not match; "u." at
# the end of a sentence does.
FORMAL_NL = re.compile(r"(?<![\w.])[Uu]w?(?!\w)")

ORDER = [
    ("languages",
     "aria-label on the language picker. Keycloak calls msg(\"languages\") in its\n#   own base template.ftl but base/login ships no such key, so without this the\n#   picker announces itself to a screen reader as the literal word \"languages\""),
    ("loginAccountTitle", "the login card title"),
    ("registerTitle", "the register card title"),
    ("doLogIn", "sign-in button + \"already have an account\" link"),
    ("doRegister", "register button + \"new here\" link"),
    ("noAccount", None),
    ("spHaveAccount", None),
    ("spHeroTitle", "hero: the brand line, untranslated on purpose (see below)"),
    ("spHeroDeck", None),
    ("spHeroLead", None),
    ("spTrustFree", None),
    ("spTrustYears", None),
    ("spTrustFair", None),
    ("spContinueWith", "{0} is the identity provider's display name"),
    ("spOrUseEmail", None),
    ("spWaysTitle", "the \"two ways in\" panel"),
    ("spWaySocial", None),
    ("spWayEmail", None),
    ("spWayEmailOnly", "used when the realm has no identity providers"),
    ("spRegisterLead", "register page: the lead under the title"),
    ("spRegisterLeadEmailOnly", None),
    ("spRegisterFoot", None),
    ("spSendResetEmail",
     "forgot-password submit. Keycloak has doSubmit (\"Submit\"), but eight other\n"
     "#   base pages share it, so it is not overridden"),
    ("spRememberedPassword",
     "forgot-password footer, in place of the base theme\u2019s \"\u00ab Back to Login\""),
    ("spFootLead", "page footer"),
    ("spFaq", None),
    ("spTerms", None),
    ("spPrivacy", None),
]

# The brand line is the landing page's <h1>. `src/i18n/resources.ts` keeps it in
# English in the Dutch bundle too, with the note: "de woordspeling op 'manage'
# overleeft geen vertaling" -- the pun does not survive translation, and the
# sign-in screen carries the same English line. Same call here, in every locale.
HERO_TITLE = "Can you manage it?"

# Keycloak's ENGLISH bundle is title case for these ("Forgot Your Password?"),
# while our own card titles are sentence case (frontend#736). Its other bundles
# are not: the Dutch is already "Bent u uw wachtwoord vergeten?" and
# "Accountinformatie bijwerken". So this is an English-only defect, and
# overriding all of them would replace correct translations, in each language's own
# capitalisation conventions, to fix a fault none of them have.
EN_ONLY = {
    "emailForgotTitle": "Forgot your password?",
    "loginProfileTitle": "Update account information",
    "loginTotpTitle": "Mobile authenticator setup",
    # Not titles, but the same fault in the same bundle, and both sit on the
    # sign-in card next to our own sentence-case copy.
    "doForgotPassword": "Forgot password?",
    "doTryAnotherWay": "Try another way",
}

# The account's name is the manager name (frontend#1093), not Keycloak's
# "username". The locales the theme does not offer keep Keycloak's own
# translation of these keys.
# `managerName` and `managerUsername` do not exist in Keycloak at all: they are
# the user-profile displayName keys (`${managerName}` on the registration form,
# `${managerUsername}` on the realm's `username` attribute). Without them the
# label renders as the raw key (theme#7, #9). `error-invalid-value` and
# `error-invalid-length` are what that attribute's pattern and length
# validators report. Their copy is deliberately GENERIC (theme#11): Keycloak
# reuses the keys for other attributes, so they must not say "manager name".
MANAGER_NAME = {
    "en": {
        "emailInstructionUsername": "Enter your manager name and we will send you instructions for setting a new password.",
        "invalidUsernameMessage": "Invalid manager name.",
        "managerName": "Manager name",
        "managerUsername": "Manager name",
        "username": "Manager name",
        "usernameOrEmail": "Manager name or email",
        "emailInstruction": "Enter your manager name or email address and we will send you instructions for setting a new password.",
        "invalidUserMessage": "Invalid manager name, email or password.",
        "invalidUsernameOrEmailMessage": "Invalid manager name or email.",
        "missingUsernameMessage": "Please enter your manager name.",
        "usernameExistsMessage": "That manager name is already taken. Please choose another.",
        "error-invalid-value": "Input text should be letters, digits, spaces",
        "error-invalid-length": "Input text should be 3-20 characters",
        # Under the register form's manager-name field (theme#42), from the
        # realm's own length validator; the second only with its known pattern.
        "spManagerNameRuleLength": "{0} to {1} characters.",
        "spManagerNameRule": "{0} to {1} characters: letters, digits and spaces.",
    },
    "nl": {
        "emailInstructionUsername": "Vul je managernaam in, dan sturen we je instructies om een nieuw wachtwoord in te stellen.",
        "invalidUsernameMessage": "Ongeldige managernaam.",
        "managerName": "Managernaam",
        "managerUsername": "Managernaam",
        "username": "Managernaam",
        "usernameOrEmail": "Managernaam of e-mailadres",
        "emailInstruction": "Vul je managernaam of e-mailadres in, dan sturen we je instructies om een nieuw wachtwoord in te stellen.",
        "invalidUserMessage": "Ongeldige managernaam, e-mailadres of wachtwoord.",
        "invalidUsernameOrEmailMessage": "Ongeldige managernaam of e-mailadres.",
        "missingUsernameMessage": "Voer je managernaam in.",
        "usernameExistsMessage": "Die managernaam is al bezet. Kies een andere.",
        "error-invalid-value": "De invoer mag alleen letters, cijfers en spaties bevatten",
        "error-invalid-length": "De invoer moet 3 tot 20 tekens bevatten",
        "spManagerNameRuleLength": "{0} tot {1} tekens.",
        "spManagerNameRule": "{0} tot {1} tekens: letters, cijfers en spaties.",
    },
    "cs": {
        "emailInstructionUsername": "Zadej své jméno manažera a pošleme ti pokyny k nastavení nového hesla.",
        "invalidUsernameMessage": "Neplatné jméno manažera.",
        "managerName": "Jméno manažera",
        "managerUsername": "Jméno manažera",
        "username": "Jméno manažera",
        "usernameOrEmail": "Jméno manažera nebo e-mail",
        "emailInstruction": "Zadej své jméno manažera nebo e-mailovou adresu a pošleme ti pokyny k nastavení nového hesla.",
        "invalidUserMessage": "Neplatné jméno manažera, e-mail nebo heslo.",
        "invalidUsernameOrEmailMessage": "Neplatné jméno manažera nebo e-mail.",
        "missingUsernameMessage": "Zadej své jméno manažera.",
        "usernameExistsMessage": "Toto jméno manažera je už obsazené. Zvol si jiné.",
        "error-invalid-value": "Zadaný text smí obsahovat pouze písmena, číslice a mezery",
        "error-invalid-length": "Zadaný text musí mít 3 až 20 znaků",
        "spManagerNameRuleLength": "{0} až {1} znaků.",
        "spManagerNameRule": "{0} až {1} znaků: písmena, číslice a mezery.",
    },
}

# Verify-email page (theme#12): the link in the mail usually opens in a new tab and
# leaves the sign-up tab on "Email verification" for good. One static line, no
# polling.
VERIFY_OTHER_TAB = {
    "en": {"spVerifyOtherTab": "Verified in another tab? You can close this one."},
    "nl": {"spVerifyOtherTab": "Al bevestigd in een ander tabblad? Dan kun je dit tabblad sluiten."},
    "cs": {"spVerifyOtherTab": "Už potvrzeno v jiném panelu? Tento panel můžeš zavřít."},
}

# Verify-email page, wrong address (theme#36): the page offered only "re-send to
# the same address". Keycloak cannot change the address from here (VERIFY_EMAIL
# blocks the account console), so the way out is its own restart-flow URL: back
# to the login page, where "Create your club" starts a fresh sign-up. The first
# account keeps its manager name, hence "a new manager name".
VERIFY_WAY_OUT = {
    "en": {
        "spVerifyWrongAddress": "Wrong address?",
        "spVerifyStartAgain": "Start again",
        "spVerifyStartAgainHint": "and create your club with the right one, under a new manager name.",
        # Under the resend link while the cooldown runs (theme#43).
        "spVerifyResendWait": "You can ask for a new link in {0} s.",
        # After a click on the resend link (theme#54): the page looked unchanged.
        "spVerifyResent": "We sent you a new email.",
    },
    "nl": {
        "spVerifyWrongAddress": "Verkeerd adres?",
        "spVerifyStartAgain": "Begin opnieuw",
        "spVerifyStartAgainHint": "en maak je club aan met het juiste, onder een nieuwe managernaam.",
        "spVerifyResendWait": "Over {0} s kun je een nieuwe link aanvragen.",
        "spVerifyResent": "We hebben je een nieuwe e-mail gestuurd.",
    },
    "cs": {
        "spVerifyWrongAddress": "Špatná adresa?",
        "spVerifyStartAgain": "Začni znovu",
        "spVerifyStartAgainHint": "a založ si klub se správnou adresou, pod novým jménem manažera.",
        "spVerifyResendWait": "Nový odkaz si můžeš vyžádat za {0} s.",
        "spVerifyResent": "Poslali jsme ti nový e-mail.",
    },
}

# Verify-email link opened in a second browser (theme#24): Keycloak cannot
# resume the sign-up there, so info.ftl and login-page-expired.ftl end on one
# button into the app instead of its stock "Back to Application" / "Click here".
# spAccountReady* (theme#62): the "Account updated" end of a sign-up finished
# in another browser, which leaves the user logged out. Keycloak ends an admin
# "execute actions" mail on the same page, so the text names no password. spExpiredLinkHint
# (theme#63): under "Action expired", before spGetNewLink.
VERIFY_DEAD_END = {
    "en": {
        "spEmailConfirmedTitle": "Your email is confirmed",
        "spContinueToApp": "Continue to SoccerProject",
        "spConfirmEmail": "Confirm my email address",
        "spGoToApp": "Go to SoccerProject",
        "spLoginRestart": "Log in again",
        "spLoginContinue": "Continue logging in",
        "spAccountReadyTitle": "Your account is ready",
        "spAccountReadyText": "One last step: log in to continue.",
        "spExpiredLinkHint": "Link no longer valid?",
    },
    "nl": {
        "spEmailConfirmedTitle": "Je e-mailadres is bevestigd",
        "spContinueToApp": "Verder naar SoccerProject",
        "spConfirmEmail": "Bevestig mijn e-mailadres",
        "spGoToApp": "Ga naar SoccerProject",
        "spLoginRestart": "Opnieuw inloggen",
        "spLoginContinue": "Verder met inloggen",
        "spAccountReadyTitle": "Je account is klaar",
        "spAccountReadyText": "Nog één stap: log in om verder te gaan.",
        "spExpiredLinkHint": "Werkt de link niet meer?",
    },
    "cs": {
        "spEmailConfirmedTitle": "Tvoje e-mailová adresa je potvrzená",
        "spContinueToApp": "Pokračovat do SoccerProject",
        "spConfirmEmail": "Potvrdit moji e-mailovou adresu",
        "spGoToApp": "Přejít do SoccerProject",
        "spLoginRestart": "Přihlásit se znovu",
        "spLoginContinue": "Pokračovat v přihlašování",
        "spAccountReadyTitle": "Tvůj účet je připravený",
        "spAccountReadyText": "Zbývá poslední krok: přihlas se a pokračuj.",
        "spExpiredLinkHint": "Odkaz už nefunguje?",
    },
}

# The account's first password (theme#20, #10 item 1). A new manager reaches
# login-update-password.ftl through the UPDATE_PASSWORD required action, and
# Keycloak titles it "Update password / You need to change your password" for an
# account that never had one. `updatePasswordTitle` is also the title when a
# reset link lands on that page, where "Choose a password" still reads right;
# the reset case gets its own message (resetPasswordMessage, see NL_JE).
# `emailVerifyInstruction2` is the verify page asking about a "code" while the
# mail carries a link (#10 item 3).
SET_PASSWORD = {
    "en": {
        "updatePasswordTitle": "Choose a password",
        "updatePasswordMessage": "Choose a password to activate your account.",
        "emailVerifyInstruction2": "No email with the link?",
    },
    "nl": {
        "updatePasswordTitle": "Kies je wachtwoord",
        "updatePasswordMessage": "Kies een wachtwoord om je account te activeren.",
        "emailVerifyInstruction2": "Geen e-mail met de link ontvangen?",
    },
    "cs": {
        "updatePasswordTitle": "Zvol si heslo",
        "updatePasswordMessage": "Pro aktivaci účtu si zvol heslo.",
        "emailVerifyInstruction2": "Nepřišel ti e-mail s odkazem?",
    },
}

# Password rules (theme#20, #10 item 2). Two halves:
#
#   * spPasswordRule* -- the list template.ftl (`spPasswordRules`) renders from
#     the realm's `passwordPolicies` bean ABOVE the fields, so every rule is
#     visible before the first keystroke instead of one at a time after a
#     failed submit.
#   * invalidPassword*Message -- what Keycloak reports when one still fails.
#     Its own copy is plural-only ("at least 1 upper case characters", Dutch
#     "minstens 1 hoofdletters").
#
# {0} is a NUMBER here (PolicyError parameters, and the bean's Integer through
# MessageFormatterMethod), which is what lets `{0,choice,...}` pick singular or
# plural. Czech has three forms: 1, 2-4, 5+.
PASSWORD_RULES = {
    "en": {
        "spPasswordRulesTitle": "Your password needs:",
        "spPasswordRuleLength": "at least {0} {0,choice,0#characters|1#character|1<characters}",
        "spPasswordRuleMaxLength": "at most {0} {0,choice,0#characters|1#character|1<characters}",
        "spPasswordRuleDigits": "at least {0} {0,choice,0#digits|1#digit|1<digits}",
        "spPasswordRuleLowerCase": "at least {0} {0,choice,0#lowercase letters|1#lowercase letter|1<lowercase letters}",
        "spPasswordRuleUpperCase": "at least {0} {0,choice,0#uppercase letters|1#uppercase letter|1<uppercase letters}",
        "spPasswordRuleSpecialChars": "at least {0} {0,choice,0#special characters|1#special character|1<special characters} (such as ! or #)",
        "spPasswordRuleNotUsername": "to differ from your manager name",
        "spPasswordRuleNotEmail": "to differ from your email address",
        "spPasswordRuleHistory": "{0,choice,0#to differ from your last {0} passwords|1#to differ from your last password|1<to differ from your last {0} passwords}",
        "invalidPasswordMinLengthMessage": "Your password needs at least {0} {0,choice,0#characters|1#character|1<characters}.",
        "invalidPasswordMaxLengthMessage": "Your password can have at most {0} {0,choice,0#characters|1#character|1<characters}.",
        "invalidPasswordMinDigitsMessage": "Your password needs at least {0} {0,choice,0#digits|1#digit|1<digits}.",
        "invalidPasswordMinLowerCaseCharsMessage": "Your password needs at least {0} {0,choice,0#lowercase letters|1#lowercase letter|1<lowercase letters}.",
        "invalidPasswordMinUpperCaseCharsMessage": "Your password needs at least {0} {0,choice,0#uppercase letters|1#uppercase letter|1<uppercase letters}.",
        "invalidPasswordMinSpecialCharsMessage": "Your password needs at least {0} {0,choice,0#special characters|1#special character|1<special characters}.",
        "invalidPasswordNotUsernameMessage": "Your password cannot be your manager name.",
        "invalidPasswordNotContainsUsernameMessage": "Your password cannot contain your manager name.",
        "invalidPasswordNotEmailMessage": "Your password cannot be your email address.",
        "invalidPasswordHistoryMessage": "{0,choice,0#Your password cannot be one of your last {0} passwords.|1#Your password cannot be your last password.|1<Your password cannot be one of your last {0} passwords.}",
    },
    "nl": {
        "spPasswordRulesTitle": "Je wachtwoord moet:",
        "spPasswordRuleLength": "minstens {0} {0,choice,0#tekens|1#teken|1<tekens} hebben",
        "spPasswordRuleMaxLength": "hoogstens {0} {0,choice,0#tekens|1#teken|1<tekens} hebben",
        "spPasswordRuleDigits": "minstens {0} {0,choice,0#cijfers|1#cijfer|1<cijfers} bevatten",
        "spPasswordRuleLowerCase": "minstens {0} {0,choice,0#kleine letters|1#kleine letter|1<kleine letters} bevatten",
        "spPasswordRuleUpperCase": "minstens {0} {0,choice,0#hoofdletters|1#hoofdletter|1<hoofdletters} bevatten",
        "spPasswordRuleSpecialChars": "minstens {0} {0,choice,0#speciale tekens|1#speciaal teken|1<speciale tekens} bevatten (zoals ! of #)",
        "spPasswordRuleNotUsername": "anders zijn dan je managernaam",
        "spPasswordRuleNotEmail": "anders zijn dan je e-mailadres",
        "spPasswordRuleHistory": "{0,choice,0#anders zijn dan je laatste {0} wachtwoorden|1#anders zijn dan je vorige wachtwoord|1<anders zijn dan je laatste {0} wachtwoorden}",
        "invalidPasswordMinLengthMessage": "Je wachtwoord moet minstens {0} {0,choice,0#tekens|1#teken|1<tekens} hebben.",
        "invalidPasswordMaxLengthMessage": "Je wachtwoord mag hoogstens {0} {0,choice,0#tekens|1#teken|1<tekens} hebben.",
        "invalidPasswordMinDigitsMessage": "Je wachtwoord moet minstens {0} {0,choice,0#cijfers|1#cijfer|1<cijfers} bevatten.",
        "invalidPasswordMinLowerCaseCharsMessage": "Je wachtwoord moet minstens {0} {0,choice,0#kleine letters|1#kleine letter|1<kleine letters} bevatten.",
        "invalidPasswordMinUpperCaseCharsMessage": "Je wachtwoord moet minstens {0} {0,choice,0#hoofdletters|1#hoofdletter|1<hoofdletters} bevatten.",
        "invalidPasswordMinSpecialCharsMessage": "Je wachtwoord moet minstens {0} {0,choice,0#speciale tekens|1#speciaal teken|1<speciale tekens} bevatten.",
        "invalidPasswordNotUsernameMessage": "Je wachtwoord mag niet je managernaam zijn.",
        "invalidPasswordNotContainsUsernameMessage": "Je wachtwoord mag je managernaam niet bevatten.",
        "invalidPasswordNotEmailMessage": "Je wachtwoord mag niet je e-mailadres zijn.",
        "invalidPasswordHistoryMessage": "{0,choice,0#Je wachtwoord mag niet een van je laatste {0} wachtwoorden zijn.|1#Je wachtwoord mag niet je vorige wachtwoord zijn.|1<Je wachtwoord mag niet een van je laatste {0} wachtwoorden zijn.}",
    },
    "cs": {
        "spPasswordRulesTitle": "Heslo musí:",
        "spPasswordRuleLength": "mít alespoň {0} {0,choice,0#znaků|1#znak|2#znaky|5#znaků}",
        "spPasswordRuleMaxLength": "mít nejvýše {0} {0,choice,0#znaků|1#znak|2#znaky|5#znaků}",
        "spPasswordRuleDigits": "obsahovat alespoň {0} {0,choice,0#číslic|1#číslici|2#číslice|5#číslic}",
        "spPasswordRuleLowerCase": "obsahovat alespoň {0} {0,choice,0#malých písmen|1#malé písmeno|2#malá písmena|5#malých písmen}",
        "spPasswordRuleUpperCase": "obsahovat alespoň {0} {0,choice,0#velkých písmen|1#velké písmeno|2#velká písmena|5#velkých písmen}",
        "spPasswordRuleSpecialChars": "obsahovat alespoň {0} {0,choice,0#speciálních znaků|1#speciální znak|2#speciální znaky|5#speciálních znaků} (třeba ! nebo #)",
        "spPasswordRuleNotUsername": "se lišit od jména manažera",
        "spPasswordRuleNotEmail": "se lišit od e-mailové adresy",
        "spPasswordRuleHistory": "{0,choice,0#se lišit od posledních {0} hesel|1#se lišit od předchozího hesla|2#se lišit od posledních {0} hesel}",
        "invalidPasswordMinLengthMessage": "Heslo musí mít alespoň {0} {0,choice,0#znaků|1#znak|2#znaky|5#znaků}.",
        "invalidPasswordMaxLengthMessage": "Heslo smí mít nejvýše {0} {0,choice,0#znaků|1#znak|2#znaky|5#znaků}.",
        "invalidPasswordMinDigitsMessage": "Heslo musí obsahovat alespoň {0} {0,choice,0#číslic|1#číslici|2#číslice|5#číslic}.",
        "invalidPasswordMinLowerCaseCharsMessage": "Heslo musí obsahovat alespoň {0} {0,choice,0#malých písmen|1#malé písmeno|2#malá písmena|5#malých písmen}.",
        "invalidPasswordMinUpperCaseCharsMessage": "Heslo musí obsahovat alespoň {0} {0,choice,0#velkých písmen|1#velké písmeno|2#velká písmena|5#velkých písmen}.",
        "invalidPasswordMinSpecialCharsMessage": "Heslo musí obsahovat alespoň {0} {0,choice,0#speciálních znaků|1#speciální znak|2#speciální znaky|5#speciálních znaků}.",
        "invalidPasswordNotUsernameMessage": "Heslo nesmí být stejné jako jméno manažera.",
        "invalidPasswordNotContainsUsernameMessage": "Heslo nesmí obsahovat jméno manažera.",
        "invalidPasswordNotEmailMessage": "Heslo nesmí být stejné jako e-mailová adresa.",
        "invalidPasswordHistoryMessage": "{0,choice,0#Heslo se nesmí shodovat s žádným z posledních {0} hesel.|1#Heslo se nesmí shodovat s předchozím heslem.|2#Heslo se nesmí shodovat s žádným z posledních {0} hesel.}",
    },
}

# Dutch tone (theme#20, #10 item 5): the game says "je", Keycloak's Dutch bundle
# says "u/uw" ("Voer uw e-mailadres in.", "Heeft u geen verificatiecode
# ontvangen"). Every base key whose Dutch value addresses the reader as "u" is
# re-worded here with "je", so the auth pages and the game speak in one voice.
# Dutch only, for the same reason EN_ONLY is English only: no other language has
# this fault, and overriding them would replace correct translations.
#
# Keys another set already re-words in "je" (MANAGER_NAME's emailInstruction*
# and missingUsernameMessage, SET_PASSWORD's updatePasswordMessage and
# emailVerifyInstruction2, loginAccountTitle in M["nl"]) are not repeated.
# Left as Keycloak has it: organization.confirm-membership.title, whose
# ${kc.org.name} placeholder is resolved by Keycloak before MessageFormat and is
# not worth the risk on a page this realm does not use.
# The generator refuses a formal "u"/"uw" in any Dutch value (see main()).
NL_JE = {
    "nl": {
        "alreadyLoggedIn": "Je bent al ingelogd.",
        "accountPasswordUpdatedMessage": "Je wachtwoord is gewijzigd.",
        "accountUpdatedMessage": "Je account is bijgewerkt.",
        "auth-username-form-help-text": "Begin met inloggen door je managernaam in te voeren",
        "auth-username-password-form-help-text": "Log in met je managernaam en wachtwoord.",
        "bypassKerberosDetail": "Je bent niet ingelogd via Kerberos of je browser kan niet met Kerberos inloggen. Klik op “doorgaan” om op een andere manier in te loggen.",
        "configureBackupCodesMessage": "Je moet back-upcodes instellen om je account te activeren.",
        "configureTotpMessage": "Je moet de mobiele authenticator instellen om je account te activeren.",
        "confirmAccountLinking": "Bevestig dat je account {0} van identity provider {1} gekoppeld wordt aan je account.",
        "confirmAccountLinkingBody": "Als je het account koppelt, kun je ook inloggen met account {0} van identity provider {1}. Ga alleen verder als je dit zelf gestart hebt en het account wilt koppelen.",
        "console-accept-terms": "Ga je akkoord met de voorwaarden? [y/n]:",
        "console-update-password": "Je moet je wachtwoord bijwerken.",
        "console-verify-email": "Je moet je e-mailadres bevestigen. We hebben een e-mail met de verificatiecode naar {0} gestuurd. Voer die code hieronder in.",
        "copyCodeInstruction": "Kopieer deze code en plak hem in je app:",
        "delegationCompleteMessage": "Je kunt dit browservenster sluiten en teruggaan naar je consoletoepassing.",
        "delegationFailedMessage": "Je kunt dit browservenster sluiten en teruggaan naar je consoletoepassing om daar opnieuw te proberen in te loggen.",
        "deleteCredentialMessage": "Wil je {0} verwijderen?",
        "deletingAccountForbidden": "Je hebt onvoldoende rechten om dit account te verwijderen. Neem contact op met de beheerder.",
        "deletingImplies": "Je account verwijderen betekent:",
        "differentUserAuthenticated": "Je bent in deze sessie al ingelogd als gebruiker “{0}”. Log eerst uit.",
        "doX509Login": "Je wordt ingelogd als:",
        "emailForgotTitle": "Wachtwoord vergeten?",
        "emailLinkIdp1": "We hebben een e-mail gestuurd met instructies om {0}-account {1} te koppelen aan je {2}-account.",
        "emailLinkIdp2": "Geen e-mail ontvangen?",
        "emailLinkIdp4": "Al bevestigd in een andere browser?",
        "emailSentMessage": "Je krijgt zo een e-mail met verdere instructies.",
        "emailVerificationPending": "We hebben een bevestigingsmail gestuurd naar {0}. Klik op “Verzenden” zonder iets te wijzigen om hem opnieuw te sturen, of vul een ander e-mailadres in.",
        "emailVerifiedAlreadyMessage": "Je e-mailadres was al bevestigd.",
        "emailVerifiedMessage": "Je e-mailadres is bevestigd.",
        "emailVerifyInstruction1": "We hebben een e-mail met een bevestigingslink gestuurd naar {0}.",
        "emailVerifyInstruction4": "Om je e-mailadres te bevestigen, sturen we je een e-mail met instructies naar {0}.",
        "emailVerifySendCooldown": "Wacht {0} seconden voor je de bevestigingsmail opnieuw verstuurt.",
        "errasingData": "Al je gegevens worden gewist",
        "federatedIdentityConfirmLinkMessage": "Er bestaat al een gebruiker met {0} {1}. Hoe wil je verdergaan?",
        "federatedIdentityConfirmOverrideMessage": "Je probeert je account {0} te koppelen aan {1}-account {2}, maar je account is al gekoppeld aan een ander {3}-account {4}. Wil je de bestaande koppeling vervangen door het nieuwe account?",
        "federatedIdentityConfirmReauthenticateMessage": "Log opnieuw in om je account te koppelen aan {0}",
        "finalDeletionConfirmation": "Als je je account verwijdert, kun je het niet meer terughalen. Klik op Annuleren om je account te houden.",
        "frontchannel-logout.message": "Je logt uit bij de volgende applicaties",
        "identity-provider-login-label": "Of log in met",
        "identityProviderAlreadyLinkedToCurrentUserMessage": "Je account is al gekoppeld aan identity provider {0}.",
        "identityProviderLinkSuccess": "Je account is gekoppeld aan {0}-account {1}.",
        "idp-email-verification-help-text": "Bevestig je account via e-mail.",
        "idp-username-password-form-help-text": "Bevestig je account door in te loggen.",
        "invalidCodeMessage": "Er ging iets mis. Probeer opnieuw in te loggen vanuit je app.",
        "kerberosNotSetUp": "Kerberos is niet goed ingesteld. Je kunt niet inloggen.",
        "linkIdpActionMessage": "Wil je je account koppelen aan {0}?",
        "linkIdpMessage": "Je moet je e-mailadres bevestigen om je account te koppelen aan {0}.",
        "loggingOutImmediately": "Je wordt meteen uitgelogd",
        "loginTotpIntro": "Je moet tweestapsverificatie instellen om dit account te kunnen gebruiken.",
        "loginTotpStep1": "Installeer een van de volgende apps op je telefoon:",
        "loginTotpStep3DeviceName": "Geef je apparaat een naam, zodat je je OTP-apparaten makkelijker beheert.",
        "logoutConfirmHeader": "Wil je uitloggen?",
        "missingEmailMessage": "Voer je e-mailadres in.",
        "missingFirstNameMessage": "Voer je voornaam in.",
        "missingLastNameMessage": "Voer je achternaam in.",
        "missingPasswordMessage": "Voer je wachtwoord in.",
        "missingTotpDeviceNameMessage": "Voer de naam van je apparaat in.",
        "missingTotpMessage": "Voer je authenticatiecode in.",
        "oauth2DeviceExpiredUserCodeMessage": "De code is verlopen. Ga terug naar je apparaat en probeer opnieuw verbinding te maken.",
        "oauth2DeviceVerificationCompleteMessage": "Je kunt dit browservenster sluiten en teruggaan naar je apparaat.",
        "oauth2DeviceVerificationFailedMessage": "Je kunt dit browservenster sluiten en teruggaan naar je apparaat om opnieuw verbinding te maken.",
        "oauthGrantInformation": "Zorg dat je {0} vertrouwt en weet hoe {0} met je gegevens omgaat.",
        "oauthGrantRequest": "Wil je deze toegangsrechten geven?",
        "oauthGrantReview": "Je kunt dit nalezen in de",
        "orgMemberAlready": "Je bent al lid van de organisatie {1}.",
        "organization.confirm-membership": "Als je op de link hieronder klikt, word je lid van de organisatie {0}:",
        "passkey-autofill-select": "Kies je passkey",
        "passkey-unsupported-browser-text": "Deze browser ondersteunt geen passkeys. Probeer een andere browser of neem contact op met je beheerder.",
        "password-help-text": "Log in met je wachtwoord.",
        "readOnlyUsernameMessage": "Je kunt je managernaam niet wijzigen.",
        "recovery-code-config-warning-message": "Druk ze af, download ze of kopieer ze naar een wachtwoordbeheerder en bewaar ze veilig. Als je deze stap annuleert, worden deze herstelcodes uit je account verwijderd.",
        "recovery-codes-download-file-description": "Herstelcodes zijn eenmalige codes waarmee je op je account kunt inloggen als je je authenticator niet bij de hand hebt.",
        "resetPasswordMessage": "Kies een nieuw wachtwoord.",
        "saml.post-form.message": "Je wordt doorgestuurd, even geduld.",
        "staleCodeMessage": "Deze pagina is verlopen. Ga terug naar je app om opnieuw in te loggen.",
        "staleEmailVerificationLink": "Deze link is verlopen. Misschien heb je je e-mailadres al eerder bevestigd.",
        "staleInviteOrgLink": "De link waarop je klikte, is niet meer geldig. Misschien is hij verlopen of al gebruikt.",
        "successLogout": "Je bent nu uitgelogd",
        "updateEmailMessage": "Je moet je e-mailadres bijwerken om je account te activeren.",
        "updateProfileMessage": "Je moet je profiel bijwerken om je account te activeren.",
        "verifyEmailMessage": "Bevestig je e-mailadres om je account te activeren.",
        "verifyOAuth2DeviceUserCode": "Voer de code van je apparaat in en klik op Verzenden",
        "webauthn-error-registration": "Je passkey registreren is mislukt. {0}",
        "webauthn-help-text": "Log in met je passkey.",
        "webauthn-passwordless-help-text": "Log zonder wachtwoord in met je passkey.",
        "webauthn-registration-init-label-prompt": "Geef je geregistreerde passkey een naam",
        "webauthn-unsupported-browser-text": "Deze browser ondersteunt geen WebAuthn. Probeer een andere browser of neem contact op met je beheerder.",
    },
}

# The account that never chose a password (theme#38, #39). With "Verify email"
# on, Keycloak drops the password from the register form and asks for it only
# after the mail link. Until then the account exists without one, so signing
# up again says "taken" and logging in says "invalid password".
#
#   * spRegisterPasswordLater -- above the register button, only when the form
#     has no password field: says the link comes first and the password after.
#   * spVerifyPasswordNext -- the same promise on the verify-email page.
#   * spNoPasswordYet + spGetNewLink -- under a failed login and under "taken"
#     on the register form, linking to Keycloak's reset-credentials flow. That
#     flow mails a link to an account with no password too. Following it does
#     NOT mark the address verified (theme#52: the action-token branch of
#     ResetCredentialEmail skips action() in 26.7.1, and 26.8.0 removed the
#     call on purpose), so VERIFY_EMAIL then sends one more mail.
#   * spNewLinkTitle -- the reset page's title when "Get a new link" opened it
#     (theme#52), instead of "Forgot your password?".
#   * spResetNoPasswordYet -- under the reset form's button: says so up front,
#     with the reset mail's spResetNoPassword (email bundles) saying it again.
#     The second mail comes only while the address is unconfirmed: an account
#     that confirmed it but left the password step gets one (theme#63).
#   * emailExistsMessage -- Keycloak's "Email already exists." in our voice.
NO_PASSWORD_YET = {
    "en": {
        "spRegisterPasswordLater": "We’ll email you a link. You choose your password there.",
        "spVerifyPasswordNext": "New account? The link is where you choose your password.",
        "spNoPasswordYet": "Created an account but no password yet?",
        "spGetNewLink": "Get a new link",
        "spNewLinkTitle": "Get a new link",
        "spResetNoPasswordYet": "No password yet? This form works for you too. The link in the email takes you to choosing your password. If your address is not confirmed yet, one more email comes first, to confirm it.",
        "emailExistsMessage": "There is already an account with this email address.",
    },
    "nl": {
        "spRegisterPasswordLater": "We mailen je een link. Daar kies je je wachtwoord.",
        "spVerifyPasswordNext": "Nieuw account? Via de link kies je je wachtwoord.",
        "spNoPasswordYet": "Account aangemaakt maar nog geen wachtwoord?",
        "spGetNewLink": "Vraag een nieuwe link aan",
        "spNewLinkTitle": "Een nieuwe link aanvragen",
        "spResetNoPasswordYet": "Nog geen wachtwoord? Ook dan gebruik je dit formulier. Via de link in de e-mail kies je je wachtwoord. Is je adres nog niet bevestigd? Dan krijg je eerst nog een e-mail om het te bevestigen.",
        "emailExistsMessage": "Er is al een account met dit e-mailadres.",
    },
    "cs": {
        "spRegisterPasswordLater": "Pošleme ti e-mailem odkaz. Tam si zvolíš heslo.",
        "spVerifyPasswordNext": "Nový účet? Přes odkaz si zvolíš heslo.",
        "spNoPasswordYet": "Účet je vytvořený, ale heslo ještě nemáš?",
        "spGetNewLink": "Pošli mi nový odkaz",
        "spNewLinkTitle": "Nový odkaz e-mailem",
        "spResetNoPasswordYet": "Ještě nemáš heslo? I tak použij tento formulář. Přes odkaz v e-mailu si zvolíš heslo. Pokud adresa ještě není potvrzená, přijde ti nejdřív ještě jeden e-mail k jejímu potvrzení.",
        "emailExistsMessage": "S touto e-mailovou adresou už účet existuje.",
    },
}

# The sign-up tab reloaded after the link was followed in another browser
# (theme#60). Keycloak has dropped that tab's login by then and answers with
# cookieNotFoundMessage, whose stock text blames cookies and points at a "Back
# to Application" button this theme does not draw. error.ftl gives that one
# error spStaleTabTitle and the button into the app. Keycloak also raises it
# for blocked cookies and a login ended in another tab, and the page cannot
# tell them apart: so the text says "log in" to everyone, then the sign-up
# case, then cookies.
# confirmEmailAddressVerification[Header] is Keycloak's extra "confirm" page
# for a fresh link in a browser without the sign-up session (info.ftl), in
# Keycloak's wording ("e-mail address validation") until now.
# cookieNotFoundMessage left NL_JE for this set.
STALE_TAB = {
    "en": {
        "spStaleTabTitle": "This page has expired",
        "cookieNotFoundMessage": "This page is no longer active. Go to SoccerProject and log in there. Did you sign up and confirm your email in another browser or on your phone? Then your account is ready. If cookies are off in your browser, turn them on first.",
        "confirmEmailAddressVerificationHeader": "Confirm your email",
        "confirmEmailAddressVerification": "Confirm that {0} is your email address.",
    },
    "nl": {
        "spStaleTabTitle": "Deze pagina is verlopen",
        "cookieNotFoundMessage": "Deze pagina is niet meer actief. Ga naar SoccerProject en log daar in. Heb je je aangemeld en je e-mailadres bevestigd in een andere browser of op je telefoon? Dan is je account klaar. Staan cookies uit in je browser? Zet ze dan eerst aan.",
        "confirmEmailAddressVerificationHeader": "Bevestig je e-mailadres",
        "confirmEmailAddressVerification": "Bevestig dat {0} je e-mailadres is.",
    },
    "cs": {
        "spStaleTabTitle": "Platnost této stránky vypršela",
        "cookieNotFoundMessage": "Tato stránka už není aktivní. Přejdi do SoccerProject a přihlas se tam. Máš e-mail potvrzený v jiném prohlížeči nebo v telefonu? Pak je tvůj účet připravený. Pokud máš v prohlížeči vypnuté cookies, nejdřív je zapni.",
        "confirmEmailAddressVerificationHeader": "Potvrď svůj e-mail",
        "confirmEmailAddressVerification": "Potvrď, že {0} je tvoje e-mailová adresa.",
    },
}

# The banner on a non-production deployment (#53) was English on every page
# (theme#66). template.ftl draws it from these, one whole phrase per kind, as
# the word order differs ("Development environment", "Ontwikkelomgeving").
# spEnvNamed takes theme.properties' environment= when it is none of the kinds.
ENV_BANNER = {
    "en": {
        "spEnvLocal": "Local environment",
        "spEnvDev": "Development environment",
        "spEnvTest": "Test environment",
        "spEnvStaging": "Staging environment",
        "spEnvNonprod": "Non-production environment",
        "spEnvNamed": "{0} environment",
    },
    "nl": {
        "spEnvLocal": "Lokale omgeving",
        "spEnvDev": "Ontwikkelomgeving",
        "spEnvTest": "Testomgeving",
        "spEnvStaging": "Stagingomgeving",
        "spEnvNonprod": "Geen productieomgeving",
        "spEnvNamed": "Omgeving: {0}",
    },
    "cs": {
        "spEnvLocal": "Lokální prostředí",
        "spEnvDev": "Vývojové prostředí",
        "spEnvTest": "Testovací prostředí",
        "spEnvStaging": "Předprodukční prostředí",
        "spEnvNonprod": "Neprodukční prostředí",
        "spEnvNamed": "Prostředí: {0}",
    },
}

# The partial sets, in the order they are written to each file:
# (name, per-locale dict, the comment above the block).
PARTIAL = [
    ("MANAGER_NAME", MANAGER_NAME, "The account name is the manager name (see MANAGER_NAME)."),
    ("VERIFY_OTHER_TAB", VERIFY_OTHER_TAB, "Verify-email page: close the stale tab (see VERIFY_OTHER_TAB)."),
    ("VERIFY_WAY_OUT", VERIFY_WAY_OUT, "Verify-email page: wrong address, start again (see VERIFY_WAY_OUT)."),
    ("VERIFY_DEAD_END", VERIFY_DEAD_END, "Verify link in a second browser: one button into the app (see VERIFY_DEAD_END)."),
    ("SET_PASSWORD", SET_PASSWORD, "The first password is chosen, not changed (see SET_PASSWORD)."),
    ("ENV_BANNER", ENV_BANNER, "Non-production banner (see ENV_BANNER)."),
    ("STALE_TAB", STALE_TAB, "Sign-up tab reloaded after the link was used elsewhere (see STALE_TAB)."),
    ("NO_PASSWORD_YET", NO_PASSWORD_YET, "The account that never chose a password (see NO_PASSWORD_YET)."),
    ("PASSWORD_RULES", PASSWORD_RULES, "Password rules, all shown up front, singular and plural (see PASSWORD_RULES)."),
    ("NL_JE", NL_JE, "Keycloak keys re-worded from “u” to “je”, Dutch only (see NL_JE)."),
]

# Keys whose value is another key's, in every locale. `termsTitle` is the terms
# page's card title; ours is the same document the footer links to, so it takes
# the footer's wording rather than Keycloak's ("Terms and Conditions", and in
# Dutch "Algemene Voorwaarden" where our footer says "Gebruiksvoorwaarden").
ALIASES = {
    "termsTitle": "spTerms",
}

M = {}

M["en"] = dict(
    spSendResetEmail="Send me a link",
    spRememberedPassword="Remembered your password?",
    languages="Language",
    loginAccountTitle="Log in",
    registerTitle="Create your club",
    doLogIn="Log in",
    doRegister="Create your club",
    noAccount="New here?",
    spHaveAccount="Already have an account?",
    spHeroDeck="Run your own football club. A few minutes a day.",
    spHeroLead="Your club plays a league match every weekday. Free in your browser since 2004, now also on mobile.",
    spTrustFree="Free to play",
    spTrustYears="Online since 2004",
    spTrustFair="Never pay-to-win",
    spContinueWith="Continue with {0}",
    spOrUseEmail="or use an email address",
    spWaysTitle="Two ways in",
    spWaySocial="Continue with your Google or Facebook account. No new password to remember.",
    spWayEmail="Or create a new account with any other email address.",
    spWayEmailOnly="Create a new account with any email address.",
    spRegisterLead="Continue with your Google or Facebook account, or create a new account with any other email address.",
    spRegisterLeadEmailOnly="Create your account with any email address.",
    spRegisterFoot="Free to play. Nothing to download and nothing to pay.",
    spFootLead="Since 2004, your favourite football manager.",
    spFaq="FAQ",
    spTerms="Terms of use",
    spPrivacy="Privacy notice",
)

M["nl"] = dict(
    spSendResetEmail="Stuur me een link",
    spRememberedPassword="Weet je je wachtwoord weer?",
    languages="Taal",
    loginAccountTitle="Inloggen",
    registerTitle="Maak je club aan",
    doLogIn="Inloggen",
    doRegister="Maak je club aan",
    noAccount="Nieuw hier?",
    spHaveAccount="Heb je al een account?",
    spHeroDeck="Leid je eigen voetbalclub. Een paar minuten per dag.",
    spHeroLead="Elke weekdag speelt jouw club een competitiewedstrijd. Gratis in je browser sinds 2004, nu ook op mobiel.",
    spTrustFree="Gratis te spelen",
    spTrustYears="Online sinds 2004",
    spTrustFair="Nooit pay-to-win",
    spContinueWith="Doorgaan met {0}",
    spOrUseEmail="of gebruik een e-mailadres",
    spWaysTitle="Twee manieren om te starten",
    spWaySocial="Ga verder met je Google- of Facebook-account. Je hoeft geen nieuw wachtwoord te onthouden.",
    spWayEmail="Of maak een nieuw account aan met een ander e-mailadres.",
    spWayEmailOnly="Maak een nieuw account aan met eender welk e-mailadres.",
    spRegisterLead="Ga verder met je Google- of Facebook-account, of maak een nieuw account aan met een ander e-mailadres.",
    spRegisterLeadEmailOnly="Maak je account aan met eender welk e-mailadres.",
    spRegisterFoot="Gratis te spelen. Niets te downloaden en niets te betalen.",
    spFootLead="Sinds 2004 jouw favoriete voetbalmanager.",
    spFaq="FAQ",
    spTerms="Gebruiksvoorwaarden",
    spPrivacy="Privacyverklaring",
)

M["fr"] = dict(
    spSendResetEmail="Envoyer le lien de réinitialisation",
    spRememberedPassword="Tu te souviens de ton mot de passe ?",
    languages="Langue",
    loginAccountTitle="Se connecter",
    registerTitle="Crée ton club",
    doLogIn="Se connecter",
    doRegister="Crée ton club",
    noAccount="Nouveau ici ?",
    spHaveAccount="Tu as déjà un compte ?",
    spHeroDeck="Dirige ton propre club de football. Quelques minutes par jour.",
    spHeroLead="Ton club dispute un match de championnat chaque jour de semaine. Gratuit dans ton navigateur depuis 2004, désormais aussi sur mobile.",
    spTrustFree="Gratuit",
    spTrustYears="En ligne depuis 2004",
    spTrustFair="Jamais de pay-to-win",
    spContinueWith="Continuer avec {0}",
    spOrUseEmail="ou utilise une adresse e-mail",
    spWaysTitle="Deux façons de commencer",
    spWaySocial="Continue avec ton compte Google ou Facebook. Aucun nouveau mot de passe à retenir.",
    spWayEmail="Ou crée un nouveau compte avec n’importe quelle autre adresse e-mail.",
    spWayEmailOnly="Crée un nouveau compte avec n’importe quelle adresse e-mail.",
    spRegisterLead="Continue avec ton compte Google ou Facebook, ou crée un nouveau compte avec n’importe quelle autre adresse e-mail.",
    spRegisterLeadEmailOnly="Crée ton compte avec n’importe quelle adresse e-mail.",
    spRegisterFoot="Gratuit. Rien à télécharger et rien à payer.",
    spFootLead="Depuis 2004, ton manager de football préféré.",
    spFaq="FAQ",
    spTerms="Conditions d’utilisation",
    spPrivacy="Politique de confidentialité",
)

M["de"] = dict(
    spSendResetEmail="Zurücksetz-E-Mail senden",
    spRememberedPassword="Passwort wieder eingefallen?",
    languages="Sprache",
    loginAccountTitle="Anmelden",
    registerTitle="Erstelle deinen Verein",
    doLogIn="Anmelden",
    doRegister="Verein erstellen",
    noAccount="Neu hier?",
    spHaveAccount="Hast du schon ein Konto?",
    spHeroDeck="Führe deinen eigenen Fußballverein. Ein paar Minuten am Tag.",
    spHeroLead="Dein Verein spielt an jedem Werktag ein Ligaspiel. Kostenlos im Browser seit 2004, jetzt auch mobil.",
    spTrustFree="Kostenlos spielbar",
    spTrustYears="Online seit 2004",
    spTrustFair="Niemals Pay-to-win",
    spContinueWith="Weiter mit {0}",
    spOrUseEmail="oder eine E-Mail-Adresse verwenden",
    spWaysTitle="Zwei Wege hinein",
    spWaySocial="Mach mit deinem Google- oder Facebook-Konto weiter — kein neues Passwort zu merken.",
    spWayEmail="Oder erstelle ein neues Konto mit einer beliebigen anderen E-Mail-Adresse.",
    spWayEmailOnly="Erstelle ein neues Konto mit einer beliebigen E-Mail-Adresse.",
    spRegisterLead="Mach mit deinem Google- oder Facebook-Konto weiter oder erstelle ein neues Konto mit einer beliebigen anderen E-Mail-Adresse.",
    spRegisterLeadEmailOnly="Erstelle dein Konto mit einer beliebigen E-Mail-Adresse.",
    spRegisterFoot="Kostenlos spielbar. Nichts herunterzuladen und nichts zu bezahlen.",
    spFootLead="Seit 2004 dein Lieblings-Fußballmanager.",
    spFaq="Häufige Fragen",
    spTerms="Nutzungsbedingungen",
    spPrivacy="Datenschutzerklärung",
)

M["es"] = dict(
    spSendResetEmail="Enviar correo de restablecimiento",
    spRememberedPassword="¿Ya recuerdas tu contraseña?",
    languages="Idioma",
    loginAccountTitle="Iniciar sesión",
    registerTitle="Crea tu club",
    doLogIn="Iniciar sesión",
    doRegister="Crea tu club",
    noAccount="¿Nuevo por aquí?",
    spHaveAccount="¿Ya tienes una cuenta?",
    spHeroDeck="Dirige tu propio club de fútbol. Unos minutos al día.",
    spHeroLead="Tu club juega un partido de liga cada día laborable. Gratis en tu navegador desde 2004, ahora también en el móvil.",
    spTrustFree="Gratis para jugar",
    spTrustYears="En línea desde 2004",
    spTrustFair="Nunca pay-to-win",
    spContinueWith="Continuar con {0}",
    spOrUseEmail="o usa una dirección de correo",
    spWaysTitle="Dos formas de entrar",
    spWaySocial="Continúa con tu cuenta de Google o Facebook: ninguna contraseña nueva que recordar.",
    spWayEmail="O crea una cuenta nueva con cualquier otra dirección de correo electrónico.",
    spWayEmailOnly="Crea una cuenta nueva con cualquier dirección de correo electrónico.",
    spRegisterLead="Continúa con tu cuenta de Google o Facebook, o crea una cuenta nueva con cualquier otra dirección de correo electrónico.",
    spRegisterLeadEmailOnly="Crea tu cuenta con cualquier dirección de correo electrónico.",
    spRegisterFoot="Gratis para jugar. Nada que descargar y nada que pagar.",
    spFootLead="Desde 2004, tu mánager de fútbol favorito.",
    spFaq="Preguntas frecuentes",
    spTerms="Términos del servicio",
    spPrivacy="Aviso de privacidad",
)

M["it"] = dict(
    spSendResetEmail="Invia e-mail di reimpostazione",
    spRememberedPassword="Ti sei ricordato la password?",
    languages="Lingua",
    loginAccountTitle="Accedi",
    registerTitle="Crea il tuo club",
    doLogIn="Accedi",
    doRegister="Crea il tuo club",
    noAccount="Nuovo qui?",
    spHaveAccount="Hai già un account?",
    spHeroDeck="Guida il tuo club di calcio. Pochi minuti al giorno.",
    spHeroLead="Il tuo club gioca una partita di campionato ogni giorno feriale. Gratis nel browser dal 2004, ora anche su mobile.",
    spTrustFree="Gratis",
    spTrustYears="Online dal 2004",
    spTrustFair="Mai pay-to-win",
    spContinueWith="Continua con {0}",
    spOrUseEmail="oppure usa un indirizzo e-mail",
    spWaysTitle="Due modi per iniziare",
    spWaySocial="Continua con il tuo account Google o Facebook: nessuna nuova password da ricordare.",
    spWayEmail="Oppure crea un nuovo account con qualsiasi altro indirizzo e-mail.",
    spWayEmailOnly="Crea un nuovo account con qualsiasi indirizzo e-mail.",
    spRegisterLead="Continua con il tuo account Google o Facebook, oppure crea un nuovo account con qualsiasi altro indirizzo e-mail.",
    spRegisterLeadEmailOnly="Crea il tuo account con qualsiasi indirizzo e-mail.",
    spRegisterFoot="Gratis. Niente da scaricare e niente da pagare.",
    spFootLead="Dal 2004, il tuo manager di calcio preferito.",
    spFaq="Domande frequenti",
    spTerms="Termini di servizio",
    spPrivacy="Informativa sulla privacy",
)

M["pt"] = dict(
    spSendResetEmail="Enviar e-mail de recuperação",
    spRememberedPassword="Já te lembras da palavra-passe?",
    languages="Idioma",
    loginAccountTitle="Iniciar sessão",
    registerTitle="Cria o teu clube",
    doLogIn="Iniciar sessão",
    doRegister="Cria o teu clube",
    noAccount="Novo por aqui?",
    spHaveAccount="Já tens uma conta?",
    spHeroDeck="Gere o teu próprio clube de futebol. Alguns minutos por dia.",
    spHeroLead="O teu clube joga um jogo do campeonato todos os dias úteis. Grátis no teu browser desde 2004, agora também no telemóvel.",
    spTrustFree="Grátis para jogar",
    spTrustYears="Online desde 2004",
    spTrustFair="Nunca pay-to-win",
    spContinueWith="Continuar com {0}",
    spOrUseEmail="ou usa um endereço de e-mail",
    spWaysTitle="Duas formas de entrar",
    spWaySocial="Continua com a tua conta Google ou Facebook — sem nova palavra-passe para memorizar.",
    spWayEmail="Ou cria uma nova conta com qualquer outro endereço de e-mail.",
    spWayEmailOnly="Cria uma nova conta com qualquer endereço de e-mail.",
    spRegisterLead="Continua com a tua conta Google ou Facebook, ou cria uma nova conta com qualquer outro endereço de e-mail.",
    spRegisterLeadEmailOnly="Cria a tua conta com qualquer endereço de e-mail.",
    spRegisterFoot="Grátis para jogar. Nada para descarregar e nada para pagar.",
    spFootLead="Desde 2004, o teu manager de futebol preferido.",
    spFaq="Perguntas frequentes",
    spTerms="Termos de serviço",
    spPrivacy="Aviso de privacidade",
)

M["pt-BR"] = dict(
    spSendResetEmail="Enviar e-mail de redefinição",
    spRememberedPassword="Lembrou sua senha?",
    languages="Idioma",
    loginAccountTitle="Entrar",
    registerTitle="Crie seu clube",
    doLogIn="Entrar",
    doRegister="Crie seu clube",
    noAccount="Novo por aqui?",
    spHaveAccount="Já tem uma conta?",
    spHeroDeck="Comande seu próprio clube de futebol. Alguns minutos por dia.",
    spHeroLead="Seu clube joga uma partida do campeonato todo dia útil. Grátis no navegador desde 2004, agora também no celular.",
    spTrustFree="Grátis para jogar",
    spTrustYears="Online desde 2004",
    spTrustFair="Nunca pay-to-win",
    spContinueWith="Continuar com {0}",
    spOrUseEmail="ou use um endereço de e-mail",
    spWaysTitle="Duas formas de entrar",
    spWaySocial="Continue com sua conta do Google ou do Facebook — nenhuma senha nova para lembrar.",
    spWayEmail="Ou crie uma nova conta com qualquer outro endereço de e-mail.",
    spWayEmailOnly="Crie uma nova conta com qualquer endereço de e-mail.",
    spRegisterLead="Continue com sua conta do Google ou do Facebook, ou crie uma nova conta com qualquer outro endereço de e-mail.",
    spRegisterLeadEmailOnly="Crie sua conta com qualquer endereço de e-mail.",
    spRegisterFoot="Grátis para jogar. Nada para baixar e nada para pagar.",
    spFootLead="Desde 2004, seu técnico de futebol favorito.",
    spFaq="Perguntas frequentes",
    spTerms="Termos de serviço",
    spPrivacy="Aviso de privacidade",
)

M["ro"] = dict(
    spSendResetEmail="Trimite e-mailul de resetare",
    spRememberedPassword="Ți-ai amintit parola?",
    languages="Limbă",
    loginAccountTitle="Autentificare",
    registerTitle="Creează-ți clubul",
    doLogIn="Autentificare",
    doRegister="Creează-ți clubul",
    noAccount="Ești nou aici?",
    spHaveAccount="Ai deja un cont?",
    spHeroDeck="Condu-ți propriul club de fotbal. Câteva minute pe zi.",
    spHeroLead="Clubul tău joacă un meci de campionat în fiecare zi lucrătoare. Gratuit în browser din 2004, acum și pe mobil.",
    spTrustFree="Gratuit",
    spTrustYears="Online din 2004",
    spTrustFair="Niciodată pay-to-win",
    spContinueWith="Continuă cu {0}",
    spOrUseEmail="sau folosește o adresă de e-mail",
    spWaysTitle="Două moduri de a intra",
    spWaySocial="Continuă cu contul tău Google sau Facebook — nicio parolă nouă de reținut.",
    spWayEmail="Sau creează un cont nou cu orice altă adresă de e-mail.",
    spWayEmailOnly="Creează un cont nou cu orice adresă de e-mail.",
    spRegisterLead="Continuă cu contul tău Google sau Facebook ori creează un cont nou cu orice altă adresă de e-mail.",
    spRegisterLeadEmailOnly="Creează-ți contul cu orice adresă de e-mail.",
    spRegisterFoot="Gratuit. Nimic de descărcat și nimic de plătit.",
    spFootLead="Din 2004, managerul tău de fotbal preferat.",
    spFaq="Întrebări frecvente",
    spTerms="Termenii serviciului",
    spPrivacy="Notă de confidențialitate",
)

M["cs"] = dict(
    spSendResetEmail="Pošli mi odkaz",
    spRememberedPassword="Vzpomněl sis na heslo?",
    languages="Jazyk",
    loginAccountTitle="Přihlásit se",
    registerTitle="Vytvoř si klub",
    doLogIn="Přihlásit se",
    doRegister="Vytvoř si klub",
    noAccount="Jsi tu nový?",
    spHaveAccount="Už máš účet?",
    spHeroDeck="Veď svůj vlastní fotbalový klub. Pár minut denně.",
    spHeroLead="Tvůj klub hraje ligový zápas každý všední den. Zdarma v prohlížeči od roku 2004, nyní i na mobilu.",
    spTrustFree="Zdarma",
    spTrustYears="Online od roku 2004",
    spTrustFair="Nikdy pay-to-win",
    # "přes" takes the accusative, which for Google and Facebook is the bare
    # name; "pomocí" would need the genitive ("pomocí Facebooku") and {0} is
    # the undeclined display name.
    spContinueWith="Pokračovat přes {0}",
    spOrUseEmail="nebo použij e-mailovou adresu",
    spWaysTitle="Dvě cesty dovnitř",
    spWaySocial="Pokračuj se svým účtem Google nebo Facebook. Nemusíš si pamatovat žádné nové heslo.",
    spWayEmail="Nebo si vytvoř nový účet s jakoukoli jinou e-mailovou adresou.",
    spWayEmailOnly="Vytvoř si nový účet s jakoukoli e-mailovou adresou.",
    spRegisterLead="Pokračuj se svým účtem Google nebo Facebook, nebo si vytvoř nový účet s jakoukoli jinou e-mailovou adresou.",
    spRegisterLeadEmailOnly="Vytvoř si účet s jakoukoli e-mailovou adresou.",
    spRegisterFoot="Zdarma. Nic ke stažení a nic k placení.",
    spFootLead="Od roku 2004 tvůj oblíbený fotbalový manažer.",
    spFaq="Časté dotazy",
    spTerms="Podmínky používání",
    spPrivacy="Zásady ochrany osobních údajů",
)

M["sk"] = dict(
    spSendResetEmail="Odoslať e-mail na obnovenie",
    spRememberedPassword="Spomenul si si heslo?",
    languages="Jazyk",
    loginAccountTitle="Prihlásiť sa",
    registerTitle="Vytvor si klub",
    doLogIn="Prihlásiť sa",
    doRegister="Vytvor si klub",
    noAccount="Si tu nový?",
    spHaveAccount="Už máš účet?",
    spHeroDeck="Veď svoj vlastný futbalový klub. Pár minút denne.",
    spHeroLead="Tvoj klub hrá ligový zápas každý pracovný deň. Zadarmo v prehliadači od roku 2004, teraz aj na mobile.",
    spTrustFree="Zadarmo",
    spTrustYears="Online od roku 2004",
    spTrustFair="Nikdy pay-to-win",
    spContinueWith="Pokračovať s {0}",
    spOrUseEmail="alebo použi e-mailovú adresu",
    spWaysTitle="Dve cesty dnu",
    spWaySocial="Pokračuj so svojím účtom Google alebo Facebook — žiadne nové heslo na zapamätanie.",
    spWayEmail="Alebo si vytvor nový účet s ľubovoľnou inou e-mailovou adresou.",
    spWayEmailOnly="Vytvor si nový účet s ľubovoľnou e-mailovou adresou.",
    spRegisterLead="Pokračuj so svojím účtom Google alebo Facebook, alebo si vytvor nový účet s ľubovoľnou inou e-mailovou adresou.",
    spRegisterLeadEmailOnly="Vytvor si účet s ľubovoľnou e-mailovou adresou.",
    spRegisterFoot="Zadarmo. Nič na stiahnutie a nič na zaplatenie.",
    spFootLead="Od roku 2004 tvoj obľúbený futbalový manažér.",
    spFaq="Časté otázky",
    spTerms="Podmienky služby",
    spPrivacy="Zásady ochrany osobných údajov",
)

M["sl"] = dict(
    spSendResetEmail="Pošlji e-pošto za ponastavitev",
    spRememberedPassword="Se spet spomniš gesla?",
    languages="Jezik",
    loginAccountTitle="Prijava",
    registerTitle="Ustvari svoj klub",
    doLogIn="Prijava",
    doRegister="Ustvari svoj klub",
    noAccount="Si nov tukaj?",
    spHaveAccount="Že imaš račun?",
    spHeroDeck="Vodi svoj lastni nogometni klub. Nekaj minut na dan.",
    spHeroLead="Tvoj klub igra ligaško tekmo vsak delovni dan. Brezplačno v brskalniku od leta 2004, zdaj tudi na mobilnem telefonu.",
    spTrustFree="Brezplačno",
    spTrustYears="Na spletu od leta 2004",
    spTrustFair="Nikoli pay-to-win",
    spContinueWith="Nadaljuj z {0}",
    spOrUseEmail="ali uporabi e-poštni naslov",
    spWaysTitle="Dve poti noter",
    spWaySocial="Nadaljuj s svojim računom Google ali Facebook — brez novega gesla za pomnjenje.",
    spWayEmail="Ali ustvari nov račun s katerim koli drugim e-poštnim naslovom.",
    spWayEmailOnly="Ustvari nov račun s katerim koli e-poštnim naslovom.",
    spRegisterLead="Nadaljuj s svojim računom Google ali Facebook ali ustvari nov račun s katerim koli drugim e-poštnim naslovom.",
    spRegisterLeadEmailOnly="Ustvari svoj račun s katerim koli e-poštnim naslovom.",
    spRegisterFoot="Brezplačno. Nič za prenos in nič za plačilo.",
    spFootLead="Od leta 2004 tvoj najljubši nogometni manager.",
    spFaq="Pogosta vprašanja",
    spTerms="Pogoji uporabe",
    spPrivacy="Obvestilo o zasebnosti",
)

M["pl"] = dict(
    spSendResetEmail="Wyślij e-mail resetujący",
    spRememberedPassword="Przypomniałeś sobie hasło?",
    languages="Język",
    loginAccountTitle="Zaloguj się",
    registerTitle="Załóż swój klub",
    doLogIn="Zaloguj się",
    doRegister="Załóż swój klub",
    noAccount="Nowy tutaj?",
    spHaveAccount="Masz już konto?",
    spHeroDeck="Prowadź własny klub piłkarski. Kilka minut dziennie.",
    spHeroLead="Twój klub gra mecz ligowy w każdy dzień roboczy. Za darmo w przeglądarce od 2004 roku, teraz także na telefonie.",
    spTrustFree="Za darmo",
    spTrustYears="Online od 2004 roku",
    spTrustFair="Nigdy pay-to-win",
    spContinueWith="Kontynuuj z {0}",
    spOrUseEmail="albo użyj adresu e-mail",
    spWaysTitle="Dwie drogi do gry",
    spWaySocial="Kontynuuj ze swoim kontem Google lub Facebook — żadnego nowego hasła do zapamiętania.",
    spWayEmail="Albo załóż nowe konto z dowolnym innym adresem e-mail.",
    spWayEmailOnly="Załóż nowe konto z dowolnym adresem e-mail.",
    spRegisterLead="Kontynuuj ze swoim kontem Google lub Facebook albo załóż nowe konto z dowolnym innym adresem e-mail.",
    spRegisterLeadEmailOnly="Załóż konto z dowolnym adresem e-mail.",
    spRegisterFoot="Za darmo. Nic do pobrania i nic do zapłaty.",
    spFootLead="Od 2004 roku Twój ulubiony menedżer piłkarski.",
    spFaq="Najczęstsze pytania",
    spTerms="Warunki korzystania",
    spPrivacy="Informacja o prywatności",
)

M["hu"] = dict(
    spSendResetEmail="Visszaállító e-mail küldése",
    spRememberedPassword="Eszedbe jutott a jelszavad?",
    languages="Nyelv",
    loginAccountTitle="Bejelentkezés",
    registerTitle="Hozd létre a klubodat",
    doLogIn="Bejelentkezés",
    doRegister="Hozd létre a klubodat",
    noAccount="Új vagy itt?",
    spHaveAccount="Van már fiókod?",
    spHeroDeck="Irányítsd a saját futballklubodat. Napi néhány perc.",
    spHeroLead="A klubod minden hétköznap bajnoki mérkőzést játszik. 2004 óta ingyen a böngésződben, most már mobilon is.",
    spTrustFree="Ingyenes",
    spTrustYears="2004 óta online",
    spTrustFair="Soha nem pay-to-win",
    spContinueWith="Folytatás ezzel: {0}",
    spOrUseEmail="vagy használj e-mail-címet",
    spWaysTitle="Két út befelé",
    spWaySocial="Folytasd a Google- vagy Facebook-fiókoddal — nincs új jelszó, amit meg kell jegyezned.",
    spWayEmail="Vagy hozz létre új fiókot bármely más e-mail-címmel.",
    spWayEmailOnly="Hozz létre új fiókot bármely e-mail-címmel.",
    spRegisterLead="Folytasd a Google- vagy Facebook-fiókoddal, vagy hozz létre új fiókot bármely más e-mail-címmel.",
    spRegisterLeadEmailOnly="Hozd létre a fiókodat bármely e-mail-címmel.",
    spRegisterFoot="Ingyenes. Nincs mit letölteni és nincs mit fizetni.",
    spFootLead="2004 óta a kedvenc futballmenedzsered.",
    spFaq="Gyakori kérdések",
    spTerms="Szolgáltatási feltételek",
    spPrivacy="Adatvédelmi tájékoztató",
)

M["hr"] = dict(
    spSendResetEmail="Pošalji e-mail za ponovno postavljanje",
    spRememberedPassword="Sjetio si se lozinke?",
    languages="Jezik",
    loginAccountTitle="Prijava",
    registerTitle="Stvori svoj klub",
    doLogIn="Prijava",
    doRegister="Stvori svoj klub",
    noAccount="Nov si ovdje?",
    spHaveAccount="Već imaš račun?",
    spHeroDeck="Vodi svoj vlastiti nogometni klub. Nekoliko minuta dnevno.",
    spHeroLead="Tvoj klub igra ligašku utakmicu svaki radni dan. Besplatno u pregledniku od 2004., sada i na mobitelu.",
    spTrustFree="Besplatno",
    spTrustYears="Online od 2004.",
    spTrustFair="Nikad pay-to-win",
    spContinueWith="Nastavi s {0}",
    spOrUseEmail="ili upotrijebi e-mail adresu",
    spWaysTitle="Dva načina za ulazak",
    spWaySocial="Nastavi sa svojim Google ili Facebook računom — bez nove lozinke za pamćenje.",
    spWayEmail="Ili otvori novi račun s bilo kojom drugom e-mail adresom.",
    spWayEmailOnly="Otvori novi račun s bilo kojom e-mail adresom.",
    spRegisterLead="Nastavi sa svojim Google ili Facebook računom ili otvori novi račun s bilo kojom drugom e-mail adresom.",
    spRegisterLeadEmailOnly="Otvori račun s bilo kojom e-mail adresom.",
    spRegisterFoot="Besplatno. Ništa za preuzimanje i ništa za platiti.",
    spFootLead="Od 2004. tvoj omiljeni nogometni menedžer.",
    spFaq="Česta pitanja",
    spTerms="Uvjeti usluge",
    spPrivacy="Obavijest o privatnosti",
)

M["el"] = dict(
    spSendResetEmail="Αποστολή email επαναφοράς",
    spRememberedPassword="Θυμήθηκες τον κωδικό σου;",
    languages="Γλώσσα",
    loginAccountTitle="Σύνδεση",
    registerTitle="Δημιούργησε τον σύλλογό σου",
    doLogIn="Σύνδεση",
    doRegister="Δημιούργησε τον σύλλογό σου",
    noAccount="Νέος εδώ;",
    spHaveAccount="Έχεις ήδη λογαριασμό;",
    spHeroDeck="Διοίκησε τη δική σου ποδοσφαιρική ομάδα. Λίγα λεπτά την ημέρα.",
    spHeroLead="Η ομάδα σου παίζει αγώνα πρωταθλήματος κάθε εργάσιμη ημέρα. Δωρεάν στον browser από το 2004, τώρα και στο κινητό.",
    spTrustFree="Δωρεάν",
    spTrustYears="Online από το 2004",
    spTrustFair="Ποτέ pay-to-win",
    spContinueWith="Συνέχεια με {0}",
    spOrUseEmail="ή χρησιμοποίησε μια διεύθυνση email",
    spWaysTitle="Δύο τρόποι για να μπεις",
    spWaySocial="Συνέχισε με τον λογαριασμό σου Google ή Facebook — κανένας νέος κωδικός για να θυμάσαι.",
    spWayEmail="Ή δημιούργησε νέο λογαριασμό με οποιαδήποτε άλλη διεύθυνση email.",
    spWayEmailOnly="Δημιούργησε νέο λογαριασμό με οποιαδήποτε διεύθυνση email.",
    spRegisterLead="Συνέχισε με τον λογαριασμό σου Google ή Facebook, ή δημιούργησε νέο λογαριασμό με οποιαδήποτε άλλη διεύθυνση email.",
    spRegisterLeadEmailOnly="Δημιούργησε τον λογαριασμό σου με οποιαδήποτε διεύθυνση email.",
    spRegisterFoot="Δωρεάν. Τίποτα για κατέβασμα και τίποτα για πληρωμή.",
    spFootLead="Από το 2004, ο αγαπημένος σου football manager.",
    spFaq="Συχνές ερωτήσεις",
    spTerms="Όροι χρήσης",
    spPrivacy="Δήλωση απορρήτου",
)

M["no"] = dict(
    spSendResetEmail="Send e-post for tilbakestilling",
    spRememberedPassword="Husket du passordet?",
    languages="Språk",
    loginAccountTitle="Logg inn",
    registerTitle="Opprett klubben din",
    doLogIn="Logg inn",
    doRegister="Opprett klubben din",
    noAccount="Ny her?",
    spHaveAccount="Har du allerede en konto?",
    spHeroDeck="Led din egen fotballklubb. Noen minutter om dagen.",
    spHeroLead="Klubben din spiller seriekamp hver ukedag. Gratis i nettleseren siden 2004, nå også på mobil.",
    spTrustFree="Gratis å spille",
    spTrustYears="På nett siden 2004",
    spTrustFair="Aldri pay-to-win",
    spContinueWith="Fortsett med {0}",
    spOrUseEmail="eller bruk en e-postadresse",
    spWaysTitle="To veier inn",
    spWaySocial="Fortsett med Google- eller Facebook-kontoen din — ingen nye passord å huske.",
    spWayEmail="Eller opprett en ny konto med en hvilken som helst annen e-postadresse.",
    spWayEmailOnly="Opprett en ny konto med en hvilken som helst e-postadresse.",
    spRegisterLead="Fortsett med Google- eller Facebook-kontoen din, eller opprett en ny konto med en hvilken som helst annen e-postadresse.",
    spRegisterLeadEmailOnly="Opprett kontoen din med en hvilken som helst e-postadresse.",
    spRegisterFoot="Gratis å spille. Ingenting å laste ned og ingenting å betale.",
    spFootLead="Siden 2004 din favorittfotballmanager.",
    spFaq="Ofte stilte spørsmål",
    spTerms="Vilkår for bruk",
    spPrivacy="Personvernerklæring",
)

M["sv"] = dict(
    spSendResetEmail="Skicka återställningsmejl",
    spRememberedPassword="Kom du ihåg lösenordet?",
    languages="Språk",
    loginAccountTitle="Logga in",
    registerTitle="Skapa din klubb",
    doLogIn="Logga in",
    doRegister="Skapa din klubb",
    noAccount="Ny här?",
    spHaveAccount="Har du redan ett konto?",
    spHeroDeck="Led din egen fotbollsklubb. Några minuter om dagen.",
    spHeroLead="Din klubb spelar en seriematch varje vardag. Gratis i webbläsaren sedan 2004, nu även i mobilen.",
    spTrustFree="Gratis att spela",
    spTrustYears="Online sedan 2004",
    spTrustFair="Aldrig pay-to-win",
    spContinueWith="Fortsätt med {0}",
    spOrUseEmail="eller använd en e-postadress",
    spWaysTitle="Två vägar in",
    spWaySocial="Fortsätt med ditt Google- eller Facebook-konto — inget nytt lösenord att komma ihåg.",
    spWayEmail="Eller skapa ett nytt konto med vilken annan e-postadress som helst.",
    spWayEmailOnly="Skapa ett nytt konto med vilken e-postadress som helst.",
    spRegisterLead="Fortsätt med ditt Google- eller Facebook-konto, eller skapa ett nytt konto med vilken annan e-postadress som helst.",
    spRegisterLeadEmailOnly="Skapa ditt konto med vilken e-postadress som helst.",
    spRegisterFoot="Gratis att spela. Inget att ladda ner och inget att betala.",
    spFootLead="Sedan 2004 din favoritfotbollsmanager.",
    spFaq="Vanliga frågor",
    spTerms="Användarvillkor",
    spPrivacy="Integritetspolicy",
)

M["da"] = dict(
    spSendResetEmail="Send nulstillingsmail",
    spRememberedPassword="Kom du i tanke om adgangskoden?",
    languages="Sprog",
    loginAccountTitle="Log ind",
    registerTitle="Opret din klub",
    doLogIn="Log ind",
    doRegister="Opret din klub",
    noAccount="Ny her?",
    spHaveAccount="Har du allerede en konto?",
    spHeroDeck="Led din egen fodboldklub. Et par minutter om dagen.",
    spHeroLead="Din klub spiller en ligakamp hver hverdag. Gratis i browseren siden 2004, nu også på mobil.",
    spTrustFree="Gratis at spille",
    spTrustYears="Online siden 2004",
    spTrustFair="Aldrig pay-to-win",
    spContinueWith="Fortsæt med {0}",
    spOrUseEmail="eller brug en e-mailadresse",
    spWaysTitle="To veje ind",
    spWaySocial="Fortsæt med din Google- eller Facebook-konto — ingen ny adgangskode at huske.",
    spWayEmail="Eller opret en ny konto med en hvilken som helst anden e-mailadresse.",
    spWayEmailOnly="Opret en ny konto med en hvilken som helst e-mailadresse.",
    spRegisterLead="Fortsæt med din Google- eller Facebook-konto, eller opret en ny konto med en hvilken som helst anden e-mailadresse.",
    spRegisterLeadEmailOnly="Opret din konto med en hvilken som helst e-mailadresse.",
    spRegisterFoot="Gratis at spille. Intet at downloade og intet at betale.",
    spFootLead="Siden 2004 din yndlingsfodboldmanager.",
    spFaq="Ofte stillede spørgsmål",
    spTerms="Servicevilkår",
    spPrivacy="Privatlivspolitik",
)

M["fi"] = dict(
    spSendResetEmail="Lähetä palautusviesti",
    spRememberedPassword="Muistitko salasanasi?",
    languages="Kieli",
    loginAccountTitle="Kirjaudu sisään",
    registerTitle="Luo oma seurasi",
    doLogIn="Kirjaudu sisään",
    doRegister="Luo oma seurasi",
    noAccount="Uusi täällä?",
    spHaveAccount="Onko sinulla jo tili?",
    spHeroDeck="Johda omaa jalkapalloseuraasi. Muutama minuutti päivässä.",
    spHeroLead="Seurasi pelaa sarjaottelun joka arkipäivä. Ilmaiseksi selaimessa vuodesta 2004, nyt myös mobiilissa.",
    spTrustFree="Ilmainen",
    spTrustYears="Verkossa vuodesta 2004",
    spTrustFair="Ei koskaan pay-to-win",
    spContinueWith="Jatka palvelulla {0}",
    spOrUseEmail="tai käytä sähköpostiosoitetta",
    spWaysTitle="Kaksi tapaa aloittaa",
    spWaySocial="Jatka Google- tai Facebook-tililläsi — ei uutta salasanaa muistettavaksi.",
    spWayEmail="Tai luo uusi tili millä tahansa muulla sähköpostiosoitteella.",
    spWayEmailOnly="Luo uusi tili millä tahansa sähköpostiosoitteella.",
    spRegisterLead="Jatka Google- tai Facebook-tililläsi tai luo uusi tili millä tahansa muulla sähköpostiosoitteella.",
    spRegisterLeadEmailOnly="Luo tilisi millä tahansa sähköpostiosoitteella.",
    spRegisterFoot="Ilmainen. Ei mitään ladattavaa eikä mitään maksettavaa.",
    spFootLead="Vuodesta 2004 suosikkijalkapallomanagerisi.",
    spFaq="Usein kysytyt kysymykset",
    spTerms="Käyttöehdot",
    spPrivacy="Tietosuojaseloste",
)

M["lt"] = dict(
    spSendResetEmail="Siųsti atkūrimo laišką",
    spRememberedPassword="Prisiminei slaptažodį?",
    languages="Kalba",
    loginAccountTitle="Prisijungti",
    registerTitle="Sukurk savo klubą",
    doLogIn="Prisijungti",
    doRegister="Sukurk savo klubą",
    noAccount="Naujokas čia?",
    spHaveAccount="Jau turi paskyrą?",
    spHeroDeck="Vadovauk savo futbolo klubui. Kelios minutės per dieną.",
    spHeroLead="Tavo klubas žaidžia lygos rungtynes kiekvieną darbo dieną. Nemokamai naršyklėje nuo 2004 m., dabar ir telefone.",
    spTrustFree="Nemokama",
    spTrustYears="Internete nuo 2004 m.",
    spTrustFair="Niekada ne pay-to-win",
    spContinueWith="Tęsti su {0}",
    spOrUseEmail="arba naudok el. pašto adresą",
    spWaysTitle="Du keliai vidun",
    spWaySocial="Tęsk su savo Google arba Facebook paskyra — jokio naujo slaptažodžio, kurį reikėtų prisiminti.",
    spWayEmail="Arba sukurk naują paskyrą su bet kuriuo kitu el. pašto adresu.",
    spWayEmailOnly="Sukurk naują paskyrą su bet kuriuo el. pašto adresu.",
    spRegisterLead="Tęsk su savo Google arba Facebook paskyra arba sukurk naują paskyrą su bet kuriuo kitu el. pašto adresu.",
    spRegisterLeadEmailOnly="Sukurk paskyrą su bet kuriuo el. pašto adresu.",
    spRegisterFoot="Nemokama. Nieko nereikia atsisiųsti ir nieko mokėti.",
    spFootLead="Nuo 2004 m. tavo mėgstamiausias futbolo vadybininkas.",
    spFaq="Dažni klausimai",
    spTerms="Naudojimo sąlygos",
    spPrivacy="Privatumo pranešimas",
)

M["lv"] = dict(
    spSendResetEmail="Nosūtīt atiestatīšanas e-pastu",
    spRememberedPassword="Atcerējies paroli?",
    languages="Valoda",
    loginAccountTitle="Pieteikties",
    registerTitle="Izveido savu klubu",
    doLogIn="Pieteikties",
    doRegister="Izveido savu klubu",
    noAccount="Jauns šeit?",
    spHaveAccount="Jau ir konts?",
    spHeroDeck="Vadi savu futbola klubu. Dažas minūtes dienā.",
    spHeroLead="Tavs klubs spēlē līgas spēli katru darbdienu. Bez maksas pārlūkprogrammā kopš 2004. gada, tagad arī mobilajā ierīcē.",
    spTrustFree="Bez maksas",
    spTrustYears="Tiešsaistē kopš 2004. gada",
    spTrustFair="Nekad pay-to-win",
    spContinueWith="Turpināt ar {0}",
    spOrUseEmail="vai izmanto e-pasta adresi",
    spWaysTitle="Divi ceļi iekšā",
    spWaySocial="Turpini ar savu Google vai Facebook kontu — nav jaunas paroles, kas jāatceras.",
    spWayEmail="Vai izveido jaunu kontu ar jebkuru citu e-pasta adresi.",
    spWayEmailOnly="Izveido jaunu kontu ar jebkuru e-pasta adresi.",
    spRegisterLead="Turpini ar savu Google vai Facebook kontu vai izveido jaunu kontu ar jebkuru citu e-pasta adresi.",
    spRegisterLeadEmailOnly="Izveido savu kontu ar jebkuru e-pasta adresi.",
    spRegisterFoot="Bez maksas. Nekas nav jālejupielādē un nekas nav jāmaksā.",
    spFootLead="Kopš 2004. gada tavs iecienītākais futbola menedžeris.",
    spFaq="Biežāk uzdotie jautājumi",
    spTerms="Pakalpojuma noteikumi",
    spPrivacy="Privātuma paziņojums",
)

M["tr"] = dict(
    spSendResetEmail="Sıfırlama e-postası gönder",
    spRememberedPassword="Şifreni hatırladın mı?",
    languages="Dil",
    loginAccountTitle="Giriş yap",
    registerTitle="Kulübünü kur",
    doLogIn="Giriş yap",
    doRegister="Kulübünü kur",
    noAccount="Burada yeni misin?",
    spHaveAccount="Zaten hesabın var mı?",
    spHeroDeck="Kendi futbol kulübünü yönet. Günde birkaç dakika.",
    spHeroLead="Kulübün her hafta içi bir lig maçı oynuyor. 2004’ten beri tarayıcında ücretsiz, artık mobilde de.",
    spTrustFree="Ücretsiz",
    spTrustYears="2004’ten beri çevrimiçi",
    spTrustFair="Asla pay-to-win değil",
    spContinueWith="{0} ile devam et",
    spOrUseEmail="ya da bir e-posta adresi kullan",
    spWaysTitle="İçeri girmenin iki yolu",
    spWaySocial="Google veya Facebook hesabınla devam et — hatırlaman gereken yeni bir şifre yok.",
    spWayEmail="Ya da başka herhangi bir e-posta adresiyle yeni bir hesap oluştur.",
    spWayEmailOnly="Herhangi bir e-posta adresiyle yeni bir hesap oluştur.",
    spRegisterLead="Google veya Facebook hesabınla devam et ya da başka herhangi bir e-posta adresiyle yeni bir hesap oluştur.",
    spRegisterLeadEmailOnly="Hesabını herhangi bir e-posta adresiyle oluştur.",
    spRegisterFoot="Ücretsiz. İndirilecek bir şey yok, ödenecek bir şey yok.",
    spFootLead="2004’ten beri en sevdiğin futbol menajeri.",
    spFaq="Sık sorulan sorular",
    spTerms="Hizmet koşulları",
    spPrivacy="Gizlilik bildirimi",
)

M["uk"] = dict(
    spSendResetEmail="Надіслати лист для відновлення",
    spRememberedPassword="Згадали пароль?",
    languages="Мова",
    loginAccountTitle="Увійти",
    registerTitle="Створи свій клуб",
    doLogIn="Увійти",
    doRegister="Створи свій клуб",
    noAccount="Уперше тут?",
    spHaveAccount="Уже маєш акаунт?",
    spHeroDeck="Керуй власним футбольним клубом. Кілька хвилин на день.",
    spHeroLead="Твій клуб грає матч чемпіонату щобудня. Безкоштовно у браузері з 2004 року, тепер і на мобільному.",
    spTrustFree="Безкоштовно",
    spTrustYears="Онлайн з 2004 року",
    spTrustFair="Ніколи не pay-to-win",
    spContinueWith="Продовжити з {0}",
    spOrUseEmail="або скористайся адресою електронної пошти",
    spWaysTitle="Два шляхи всередину",
    spWaySocial="Продовжуй зі своїм акаунтом Google або Facebook — жодного нового пароля запам’ятовувати.",
    spWayEmail="Або створи новий акаунт із будь-якою іншою адресою електронної пошти.",
    spWayEmailOnly="Створи новий акаунт із будь-якою адресою електронної пошти.",
    spRegisterLead="Продовжуй зі своїм акаунтом Google або Facebook чи створи новий акаунт із будь-якою іншою адресою електронної пошти.",
    spRegisterLeadEmailOnly="Створи акаунт із будь-якою адресою електронної пошти.",
    spRegisterFoot="Безкоштовно. Нічого не треба завантажувати і нічого платити.",
    spFootLead="З 2004 року твій улюблений футбольний менеджер.",
    spFaq="Часті запитання",
    spTerms="Умови користування",
    spPrivacy="Повідомлення про конфіденційність",
)

M["ru"] = dict(
    spSendResetEmail="Отправить письмо для сброса",
    spRememberedPassword="Вспомнили пароль?",
    languages="Язык",
    loginAccountTitle="Войти",
    registerTitle="Создай свой клуб",
    doLogIn="Войти",
    doRegister="Создай свой клуб",
    noAccount="Впервые здесь?",
    spHaveAccount="Уже есть аккаунт?",
    spHeroDeck="Управляй собственным футбольным клубом. Несколько минут в день.",
    spHeroLead="Твой клуб играет матч чемпионата каждый будний день. Бесплатно в браузере с 2004 года, теперь и на мобильном.",
    spTrustFree="Бесплатно",
    spTrustYears="Онлайн с 2004 года",
    spTrustFair="Никогда не pay-to-win",
    spContinueWith="Продолжить с {0}",
    spOrUseEmail="или используй адрес электронной почты",
    spWaysTitle="Два пути внутрь",
    spWaySocial="Продолжай со своим аккаунтом Google или Facebook — не нужно запоминать новый пароль.",
    spWayEmail="Или создай новый аккаунт с любым другим адресом электронной почты.",
    spWayEmailOnly="Создай новый аккаунт с любым адресом электронной почты.",
    spRegisterLead="Продолжай со своим аккаунтом Google или Facebook либо создай новый аккаунт с любым другим адресом электронной почты.",
    spRegisterLeadEmailOnly="Создай аккаунт с любым адресом электронной почты.",
    spRegisterFoot="Бесплатно. Ничего не нужно скачивать и ничего платить.",
    spFootLead="С 2004 года твой любимый футбольный менеджер.",
    spFaq="Частые вопросы",
    spTerms="Условия использования",
    spPrivacy="Уведомление о конфиденциальности",
)

M["ca"] = dict(
    spSendResetEmail="Envia el correu de restabliment",
    spRememberedPassword="Ja recordes la contrasenya?",
    languages="Idioma",
    loginAccountTitle="Inicia la sessió",
    registerTitle="Crea el teu club",
    doLogIn="Inicia la sessió",
    doRegister="Crea el teu club",
    noAccount="Ets nou aquí?",
    spHaveAccount="Ja tens un compte?",
    spHeroDeck="Dirigeix el teu propi club de futbol. Uns minuts al dia.",
    spHeroLead="El teu club juga un partit de lliga cada dia feiner. Gratis al navegador des del 2004, ara també al mòbil.",
    spTrustFree="Gratis",
    spTrustYears="En línia des del 2004",
    spTrustFair="Mai pay-to-win",
    spContinueWith="Continua amb {0}",
    spOrUseEmail="o fes servir una adreça electrònica",
    spWaysTitle="Dues maneres d’entrar",
    spWaySocial="Continua amb el teu compte de Google o Facebook: cap contrasenya nova per recordar.",
    spWayEmail="O crea un compte nou amb qualsevol altra adreça electrònica.",
    spWayEmailOnly="Crea un compte nou amb qualsevol adreça electrònica.",
    spRegisterLead="Continua amb el teu compte de Google o Facebook, o crea un compte nou amb qualsevol altra adreça electrònica.",
    spRegisterLeadEmailOnly="Crea el teu compte amb qualsevol adreça electrònica.",
    spRegisterFoot="Gratis. Res per descarregar i res per pagar.",
    spFootLead="Des del 2004, el teu mànager de futbol preferit.",
    spFaq="Preguntes freqüents",
    spTerms="Condicions del servei",
    spPrivacy="Avís de privadesa",
)

M["id"] = dict(
    spSendResetEmail="Kirim email pengaturan ulang",
    spRememberedPassword="Sudah ingat kata sandimu?",
    languages="Bahasa",
    loginAccountTitle="Masuk",
    registerTitle="Buat klubmu",
    doLogIn="Masuk",
    doRegister="Buat klubmu",
    noAccount="Baru di sini?",
    spHaveAccount="Sudah punya akun?",
    spHeroDeck="Kelola klub sepak bolamu sendiri. Beberapa menit sehari.",
    spHeroLead="Klubmu bermain satu pertandingan liga setiap hari kerja. Gratis di browser sejak 2004, sekarang juga di ponsel.",
    spTrustFree="Gratis dimainkan",
    spTrustYears="Online sejak 2004",
    spTrustFair="Tidak pernah pay-to-win",
    spContinueWith="Lanjutkan dengan {0}",
    spOrUseEmail="atau gunakan alamat email",
    spWaysTitle="Dua cara masuk",
    spWaySocial="Lanjutkan dengan akun Google atau Facebook-mu — tidak ada kata sandi baru yang harus diingat.",
    spWayEmail="Atau buat akun baru dengan alamat email lain mana pun.",
    spWayEmailOnly="Buat akun baru dengan alamat email mana pun.",
    spRegisterLead="Lanjutkan dengan akun Google atau Facebook-mu, atau buat akun baru dengan alamat email lain mana pun.",
    spRegisterLeadEmailOnly="Buat akunmu dengan alamat email mana pun.",
    spRegisterFoot="Gratis dimainkan. Tidak ada yang perlu diunduh dan tidak ada yang perlu dibayar.",
    spFootLead="Sejak 2004, manajer sepak bola favoritmu.",
    spFaq="Pertanyaan umum",
    spTerms="Ketentuan layanan",
    spPrivacy="Pemberitahuan privasi",
)

M["ja"] = dict(
    spSendResetEmail="再設定メールを送信",
    spRememberedPassword="パスワードを思い出しましたか？",
    languages="言語",
    loginAccountTitle="ログイン",
    registerTitle="クラブを作成",
    doLogIn="ログイン",
    doRegister="クラブを作成",
    noAccount="はじめての方ですか？",
    spHaveAccount="すでにアカウントをお持ちですか？",
    spHeroDeck="自分のサッカークラブを運営しよう。1日数分から。",
    spHeroLead="あなたのクラブは平日毎日リーグ戦を戦います。2004年からブラウザで無料、今はスマートフォンでも。",
    spTrustFree="無料でプレイ",
    spTrustYears="2004年からオンライン",
    spTrustFair="課金で勝てるゲームではありません",
    spContinueWith="{0} で続行",
    spOrUseEmail="またはメールアドレスを使う",
    spWaysTitle="参加方法は2つ",
    spWaySocial="Google または Facebook のアカウントでそのまま続行できます。新しいパスワードを覚える必要はありません。",
    spWayEmail="または、ほかの好きなメールアドレスで新しいアカウントを作成できます。",
    spWayEmailOnly="好きなメールアドレスで新しいアカウントを作成できます。",
    spRegisterLead="Google または Facebook のアカウントで続行するか、ほかの好きなメールアドレスで新しいアカウントを作成してください。",
    spRegisterLeadEmailOnly="好きなメールアドレスでアカウントを作成してください。",
    spRegisterFoot="無料でプレイ。ダウンロードも支払いも不要です。",
    spFootLead="2004年から、あなたのお気に入りのサッカーマネージャー。",
    spFaq="よくある質問",
    spTerms="利用規約",
    spPrivacy="プライバシーに関する通知",
)

M["ko"] = dict(
    spSendResetEmail="재설정 메일 보내기",
    spRememberedPassword="비밀번호가 기억나셨나요?",
    languages="언어",
    loginAccountTitle="로그인",
    registerTitle="클럽 만들기",
    doLogIn="로그인",
    doRegister="클럽 만들기",
    noAccount="처음이신가요?",
    spHaveAccount="이미 계정이 있으신가요?",
    spHeroDeck="나만의 축구 클럽을 운영하세요. 하루 몇 분이면 충분합니다.",
    spHeroLead="당신의 클럽은 평일마다 리그 경기를 치릅니다. 2004년부터 브라우저에서 무료로, 이제 모바일에서도.",
    spTrustFree="무료 플레이",
    spTrustYears="2004년부터 서비스 중",
    spTrustFair="절대 페이 투 윈 아님",
    spContinueWith="{0}(으)로 계속하기",
    spOrUseEmail="또는 이메일 주소 사용",
    spWaysTitle="시작하는 두 가지 방법",
    spWaySocial="Google 또는 Facebook 계정으로 바로 계속하세요. 새 비밀번호를 외울 필요가 없습니다.",
    spWayEmail="또는 다른 아무 이메일 주소로 새 계정을 만드세요.",
    spWayEmailOnly="아무 이메일 주소로 새 계정을 만드세요.",
    spRegisterLead="Google 또는 Facebook 계정으로 계속하거나, 다른 아무 이메일 주소로 새 계정을 만드세요.",
    spRegisterLeadEmailOnly="아무 이메일 주소로 계정을 만드세요.",
    spRegisterFoot="무료 플레이. 내려받을 것도, 결제할 것도 없습니다.",
    spFootLead="2004년부터, 당신이 가장 좋아하는 축구 매니저.",
    spFaq="자주 묻는 질문",
    spTerms="서비스 약관",
    spPrivacy="개인정보 처리방침",
)

M["zh-CN"] = dict(
    spSendResetEmail="发送重置邮件",
    spRememberedPassword="想起密码了？",
    languages="语言",
    loginAccountTitle="登录",
    registerTitle="创建你的俱乐部",
    doLogIn="登录",
    doRegister="创建你的俱乐部",
    noAccount="第一次来？",
    spHaveAccount="已经有账号了？",
    spHeroDeck="经营属于你自己的足球俱乐部。每天几分钟。",
    spHeroLead="你的俱乐部每个工作日都有一场联赛。自 2004 年起在浏览器中免费畅玩，现在也支持手机。",
    spTrustFree="免费游玩",
    spTrustYears="自 2004 年起在线",
    spTrustFair="绝不付费致胜",
    spContinueWith="使用 {0} 继续",
    spOrUseEmail="或使用电子邮件地址",
    spWaysTitle="两种加入方式",
    spWaySocial="使用你的 Google 或 Facebook 账号直接继续，无需记住新密码。",
    spWayEmail="或者用任意其他电子邮件地址创建新账号。",
    spWayEmailOnly="用任意电子邮件地址创建新账号。",
    spRegisterLead="使用你的 Google 或 Facebook 账号继续，或者用任意其他电子邮件地址创建新账号。",
    spRegisterLeadEmailOnly="用任意电子邮件地址创建你的账号。",
    spRegisterFoot="免费游玩。无需下载，无需付费。",
    spFootLead="自 2004 年起，你最喜欢的足球经理游戏。",
    spFaq="常见问题",
    spTerms="服务条款",
    spPrivacy="隐私声明",
)

# Locale code -> messages_<suffix>.properties. Keycloak turns a locale into a
# bundle name the way java.util.ResourceBundle does (FileBasedTheme.
# toBundleName), so `pt-BR` is `pt_BR`; and for `zh-CN` it additionally loads
# `zh_Hans`, which is the name Keycloak's own community bundle uses.
FILE_SUFFIX = {"pt-BR": "pt_BR", "zh-CN": "zh_Hans"}

HEADER = """# SoccerProject.com — %(name)s
#
# GENERATED by tools/gen_messages.py — edit the copy there, not here, so that
# a new key cannot land in some locales and not others.
#
# This file holds base Keycloak keys re-worded in the product's own voice,
# the theme's own sp* keys, and strings Keycloak's bundle for this locale
# lacks. Every other string on these pages is Keycloak's own translation.
"""

LOCALE_NAMES = {
    "en": "English", "nl": "Nederlands", "fr": "Français", "de": "Deutsch",
    "es": "Español", "it": "Italiano", "pt": "Português",
    "pt-BR": "Português (Brasil)", "ro": "Română",
    "cs": "Čeština", "sk": "Slovenčina", "sl": "Slovenščina",
    "pl": "Polski", "hu": "Magyar", "hr": "Hrvatski",
    "bg": "Български", "et": "Eesti keel",
    "el": "Ελληνικά", "no": "Norsk",
    "sv": "Svenska", "da": "Dansk", "fi": "Suomi", "lt": "Lietuvių",
    "lv": "Latviešu", "tr": "Türkçe",
    "uk": "Українська",
    "ru": "Русский", "ca": "Català",
    "id": "Bahasa Indonesia", "ja": "日本語",
    "ko": "한국어", "zh-CN": "中文",
}


def offered_locales(theme="login"):
    """The locales= of themes/soccerproject/<theme>/theme.properties."""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir,
                        "themes", "soccerproject", theme, "theme.properties")
    with io.open(path, encoding="utf-8") as fh:
        return re.search(r"^locales=(.+)$", fh.read(), re.M).group(1).strip().split(",")


def load_translations(problems):
    """Folds tools/login/<locale>.properties into M and PARTIAL."""
    here = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(here, "login")
    with io.open(os.path.join(here, "render", "keycloak-base-messages_en.properties"), encoding="utf-8") as fh:
        base = {line.partition("=")[0].strip() for line in fh.read().splitlines()}
    for code in offered_locales():
        if code not in ("en", "nl", "cs") and not os.path.isfile(os.path.join(folder, code + ".properties")):
            problems.append("%s is in locales= but has no tools/login/%s.properties" % (code, code))
    gaps = {}
    for filename in sorted(os.listdir(folder)):
        code, ext = os.path.splitext(filename)
        if ext != ".properties":
            continue
        rest = {}
        with io.open(os.path.join(folder, filename), encoding="utf-8") as fh:
            for line in fh.read().splitlines():
                if not line.strip() or line.startswith("#"):
                    continue
                key, sep, value = line.partition("=")
                # One plain line per key: no continuation, no padding.
                if not sep or not key or key != key.strip() or not value.strip() or line.endswith("\\"):
                    problems.append("%s: bad line in tools/login: %s" % (code, line[:60]))
                    continue
                if key in rest:
                    problems.append("%s: %s appears twice in tools/login" % (code, key))
                # The one escape these files use: "\:", as in Keycloak's bundles.
                rest[key] = value.replace("\\:", ":")
        for name, sets, _ in PARTIAL:
            if name == "NL_JE":
                continue
            missing = [k for k in sets["en"] if k not in rest]
            if missing:
                problems.append("%s: %s missing %s" % (code, name, missing))
            sets[code] = {k: rest.pop(k) for k in sets["en"] if k in rest}
        if code not in M:
            M[code] = {k: rest.pop(k) for k, _ in ORDER if k in rest}
        unknown = sorted(k for k in rest if k not in base)
        if unknown:
            problems.append("%s: not a Keycloak key: %s" % (code, unknown))
        gaps[code] = rest
    PARTIAL.append(("GAPS", gaps, "Keycloak strings its own bundle for this locale lacks."))


def escape(value):
    # .properties escaping. The files are UTF-8 (Keycloak reads them charset
    # aware, PropertiesUtil), so only the structural characters need escaping.
    return value.replace("\\", "\\\\").replace("\n", "\\n")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("SP_MESSAGES_DIR")
    if not out_dir:
        raise SystemExit("set SP_MESSAGES_DIR")

    keys = [k for k, _ in ORDER] + sorted(ALIASES)
    problems = []
    load_translations(problems)

    for code, values in M.items():
        values = dict(values)
        values["spHeroTitle"] = HERO_TITLE
        for key, source in ALIASES.items():
            values[key] = values[source]
        if code == "en":
            values.update(EN_ONLY)
        allowed = set(keys) | (set(EN_ONLY) if code == "en" else set())
        for name, sets, _ in PARTIAL:
            part = sets.get(code, {})
            clash = [k for k in part if k in values]
            if clash:
                problems.append("%s: %s re-sets %s" % (code, name, clash))
            values.update(part)
            allowed |= set(part)
        missing = [k for k in keys if k not in values]
        extra = [k for k in values if k not in allowed]
        if missing:
            problems.append("%s missing %s" % (code, missing))
        if extra:
            problems.append("%s has unknown %s" % (code, extra))
        for k, v in values.items():
            if "'" in v:
                problems.append("%s/%s contains an ASCII apostrophe (MessageFormat eats it)" % (code, k))
            if code == "nl" and FORMAL_NL.search(v):
                problems.append("nl/%s addresses the reader as “u”; the game says “je”" % k)
        M[code] = values

    if problems:
        raise SystemExit("\n".join(problems))

    for code in sorted(M):
        suffix = FILE_SUFFIX.get(code, code)
        path = os.path.join(out_dir, "messages_%s.properties" % suffix)
        with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(HEADER % {"name": LOCALE_NAMES[code]})
            for key, note in ORDER:
                if note:
                    fh.write("\n# %s\n" % note)
                fh.write("%s=%s\n" % (key, escape(M[code][key])))
            fh.write("\n# Keycloak keys taking a value from one of ours (see ALIASES).\n")
            for key in sorted(ALIASES):
                fh.write("%s=%s\n" % (key, escape(M[code][key])))
            if code == "en":
                fh.write("\n# Sentence case, English only (see EN_ONLY).\n")
                for key in sorted(EN_ONLY):
                    fh.write("%s=%s\n" % (key, escape(M[code][key])))
            for _, sets, comment in PARTIAL:
                if code in sets:
                    fh.write("\n# %s\n" % comment)
                    for key in sorted(sets[code]):
                        fh.write("%s=%s\n" % (key, escape(M[code][key])))
        print(path)

    print("%d locales, %d common keys each (the offered ones carry more)" % (len(M), len(keys)))


if __name__ == "__main__":
    main()
