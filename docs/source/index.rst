Flask-WEL - Flask-WEb-Elements
==============================

*modeled after Flask-Restful - up to the frontend!*

Map a Python backend to Web Components, with minimal JavaScript: a
SQLAlchemy model becomes a live Lit element, with auto-generated REST
endpoints. For backend developers who do not need a full frontend
during beta; a modern multi-device SPA is a separate frontend job.

Flask-WEL is agnostic from server logic: no auth, no business rules.
Override ``get``/``post``/``delete`` on the model, or serve the API
yourself with ``external_url`` (see :ref:`introduction`).

This documentation describes the SSE transport of the ``dev-sse``
branch (``flask-wel==0.3.0.dev3``): live updates stream over
Server-Sent Events, no socket library. The latest stable release on
PyPI is still 0.2.4 (Socket.IO, ``master``).

.. toctree::
   :maxdepth: 2
   :caption: Contents:

   introduction
   webcomponent_base
   web_component_base_js
