
import secrets


# ==========================================
# INITIAL SHOP OWNER LOGIN
# ==========================================

OWNER_USERNAME = "shopowner"
OWNER_PASSWORD = "Ration@123"


# ==========================================
# VERIFY OWNER LOGIN
# ==========================================

def verify_owner(username, password, db=None):

    """
    Verifies the initial shop owner.

    Returns owner details after successful login.
    Returns None if credentials are incorrect.
    """

    username = str(username or "").strip()

    password = str(password or "")

    if not username or not password:
        return None

    try:

        username_valid = secrets.compare_digest(
            username,
            OWNER_USERNAME
        )

        password_valid = secrets.compare_digest(
            password,
            OWNER_PASSWORD
        )

        if username_valid and password_valid:

            return {

                "role": "shop_owner",

                "username": OWNER_USERNAME,

                "shop_id": "single_shop",

                "owner_id": "initial_owner"

            }

        return None

    except Exception:

        return None


# ==========================================
# CHECK OWNER SESSION
# ==========================================

def is_owner_authenticated(owner_data):

    """
    Checks whether valid owner session information exists.
    """

    if not isinstance(owner_data, dict):
        return False

    return (
        owner_data.get("role") == "shop_owner"
        and owner_data.get("username") == OWNER_USERNAME
        and owner_data.get("owner_id") == "initial_owner"
    )
