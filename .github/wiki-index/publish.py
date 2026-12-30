import base64
import os
import subprocess
import sys
from pathlib import Path

token = os.environ.pop("APP_INSTALLATION_TOKEN", "")
url = "https://github.com/aiwylllc/canabo-wiki.git"
ref = "refs/heads/master"
runner = Path(__file__).with_name("generate.py")


def tip():
    return subprocess.check_output(["git", "ls-remote", "--exit-code", url, ref]).split()[0].decode()


for attempt in range(8):
    parent, commit = subprocess.check_output(
        [sys.executable, "-I", "-B", str(runner), "prepare"], text=True
    ).split()
    if tip() != parent:
        continue
    if commit == "-":
        print("Wiki indexes already current at", parent)
        break
    if not token:
        sys.exit("::error::Missing trusted production_app.outputs.token binding for GitHub App 6433428, installation 198555574, repository 1516069636. Save required.")
    auth = base64.b64encode(("x-access-token:" + token).encode()).decode()
    env = dict(os.environ, GIT_CONFIG_COUNT="1",
               GIT_CONFIG_KEY_0="http.https://github.com/aiwylllc/canabo-wiki.git.extraheader",
               GIT_CONFIG_VALUE_0="AUTHORIZATION: basic " + auth)
    result = subprocess.run(["git", "push", "--quiet", "--no-verify", "--no-follow-tags",
                             url, commit + ":" + ref], env=env, stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL)
    current = tip()
    if current == commit:
        print("Saved generated Wiki indexes", commit, "parent", parent)
        break
    if current == parent and result.returncode:
        sys.exit("::error::Production App push rejected without a HEAD change")
    print("Production HEAD advanced, regenerating")
else:
    sys.exit("::error::Production HEAD did not settle within eight attempts")
