"""Pages for Cipher's iPhone and Mac app: help, its privacy policy, and where a room link
lands for someone who doesn't have the app. None of them needs a script, so none can run
(see CSP_NO_SCRIPTS): what's after the # in a room link is the way into the room."""
from flask import Blueprint, render_template

native_bp = Blueprint("native", __name__)

# The app's page on the App Store. Until there is one, the pages say it isn't out yet.
STORE_URL = "https://apps.apple.com/app/id6852926490"

# Apple reviews the Mac version separately. Until it's out too, the pages say so.
MAC_IS_OUT = False


@native_bp.context_processor
def store():
    return {"store_url": STORE_URL, "mac_is_out": MAC_IS_OUT}


@native_bp.route("/app")
def about():
    return render_template("native/help.html")


@native_bp.route("/app/privacy")
def privacy():
    return render_template("native/privacy.html")


@native_bp.route("/i")
def invite():
    return render_template("native/invite.html")
