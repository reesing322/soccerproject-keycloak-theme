"""Check the hand-written email and account bundles (theme#34, theme#71).

    python3 tools/check_email_messages.py [path/to/org.keycloak.keycloak-themes-<ver>.jar]

Always, for every locale in the theme's locales=, email and account: each key of
messages_en is there, with the same {n} and {{name}} arguments, and no value
has an ASCII apostrophe. Dutch also has no formal "u"/"uw", the rule
gen_messages.py enforces for the login bundle.

With Keycloak's themes jar (copy it out of the image, see README): every key of
Keycloak's own Dutch email bundle that says "u"/"uw" must be overridden here, and
each override may only use {n} arguments the key it replaces has (leaving one
out is fine: ours drop the realm name and say SoccerProject.com). Run it
after a Keycloak upgrade: a new or changed base mail shows up as a failure.
"""

import io
import os
import re
import sys
import zipfile

sys.dont_write_bytecode = True  # no tools/__pycache__ from the import below
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # also under python3 -I
from gen_messages import FORMAL_NL, offered_locales  # noqa: E402

BUNDLE = "themes/soccerproject/email/messages/messages_nl.properties"
BASE = "theme/base/email/messages/messages_nl.properties"
ARG = re.compile(r"\{(\d+)")
ANY_ARG = re.compile(r"\{\{\w+\}\}|\{\d+")

# Overridden by our own HTML templates, so their base text never reaches a player.
UNUSED = {"emailVerificationBodyHtml", "passwordResetBodyHtml"}


def parse(text):
    """key=value lines only. Fails on a continuation line rather than misread it:
    neither bundle uses one, so a Keycloak upgrade that does gets a parser."""
    values = {}
    for line in text.splitlines():
        if line.endswith("\\") and not line.endswith("\\\\"):
            raise SystemExit("continuation line, not supported: %s" % line[:60])
        if not line.strip() or line.lstrip().startswith(("#", "!")) or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value
    return values


def check_parity(root, problems):
    count = 0
    for theme in ("email", "account"):
        folder = os.path.join(root, "themes", "soccerproject", theme, "messages")
        bundles = {}
        for code in offered_locales(theme):
            path = os.path.join(folder, "messages_%s.properties" % code)
            if not os.path.isfile(path):
                problems.append("%s/%s: no messages_%s.properties" % (theme, code, code))
                continue
            with io.open(path, encoding="utf-8") as fh:
                bundles[code] = parse(fh.read())
        for code, bundle in bundles.items():
            count += 1
            for key, value in bundle.items():
                if "'" in value:
                    problems.append("%s/%s: %s has an ASCII apostrophe (MessageFormat eats it)" % (theme, code, key))
            for key, value in bundles.get("en", {}).items():
                if not bundle.get(key, "").strip():
                    problems.append("%s/%s: %s is missing" % (theme, code, key))
                    continue
                want, got = set(ANY_ARG.findall(value)), set(ANY_ARG.findall(bundle[key]))
                if want != got:
                    problems.append("%s/%s: %s has arguments %s, en has %s" % (
                        theme, code, key, sorted(got), sorted(want)))
    return count


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with io.open(os.path.join(root, BUNDLE), encoding="utf-8") as fh:
        ours = parse(fh.read())

    problems = []
    count = check_parity(root, problems)
    for key, value in ours.items():
        if FORMAL_NL.search(value):
            problems.append("%s addresses the reader as “u”; the game says “je”" % key)

    if len(sys.argv) > 1:
        base = parse(zipfile.ZipFile(sys.argv[1]).read(BASE).decode("utf-8"))
        for key, value in sorted(base.items()):
            if key in UNUSED or not FORMAL_NL.search(value):
                continue
            if key not in ours:
                problems.append("%s: Keycloak’s Dutch says “u” and we do not override it" % key)
            else:
                unknown = set(ARG.findall(ours[key])) - set(ARG.findall(value))
                if unknown:
                    problems.append("%s uses {%s}, which Keycloak does not pass to this key" % (
                        key, "}, {".join(sorted(unknown))))

    if problems:
        raise SystemExit("\n".join(problems))
    print("%d email and account bundles match en" % count)
    print("%s: %d keys, no formal “u”%s" % (BUNDLE, len(ours), ", every formal base key overridden" if len(sys.argv) > 1 else ""))


if __name__ == "__main__":
    main()
