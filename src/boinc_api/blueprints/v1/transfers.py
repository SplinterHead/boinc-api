from flask import Blueprint, abort, current_app, request

blueprint = Blueprint(name="transfers", import_name=__name__, url_prefix="/transfers")


@blueprint.route("/all", methods=["GET"])
def get_all_transfers():
    """Return all file transfers for the requested BOINC client."""
    client_id = request.args["client"]
    client = current_app.config["clients"].get(client_id)
    if client is None:
        abort(404)
    return client["instance"].get_file_transfers()
