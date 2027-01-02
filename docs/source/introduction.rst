.. _introduction:

Quick Start
===========

Install the SSE dev release (exact pin: pip skips pre-releases
otherwise), with the gevent extra for serving:

.. code-block:: shell

    pip install 'flask-wel[gevent]==0.3.0.dev3'

Example: Todo App
-----------------

Define the component view in a Jinja template, ``templates/todo.html``
(element ``<todo-item>``):

.. code-block:: jinja

    {% extends "webcomponent_base.js" %}
    {% block render %}${this.todo}{% endblock %}
    {% block form %}
    <form onsubmit="return false;">
      <input id="todo"><button @click="${this.add_event}">Add</button>
    </form>
    {% endblock %}

Create the Flask application and register the component:

.. code-block:: python

    from flask import render_template
    from flask_wel.webcomponent_base import FlaskWelApp, db

    class Todo(db.Model):
        todo = db.Column(db.String(80))

    class TodoApp(FlaskWelApp):
        def __init__(self):
            super().__init__(__name__)
            self.register_blueprint(Todo.configure_blueprint())
            self.add_url_rule('/', 'index',
                              lambda: render_template('app.html'))

    app = TodoApp()

Load the component in ``templates/app.html``, then use the elements:
``<ul-todo-item>`` lists all, ``<form-todo-item>`` is the add form,
``<todo-item index=1>`` shows the todo of index 1:

.. code-block:: html

    <script src="{{ url_for('todo-item.static', filename='element.js') }}"></script>
    <script type="module" src="{{ url_for('todo-item.webcomponent') }}"></script>
    <ul-todo-item></ul-todo-item><form-todo-item></form-todo-item>

Serve with one gevent worker, so each SSE stream is a greenlet, not
a thread (subscribers live in this process; scaling the DB/API out
is the developer's side):

.. code-block:: shell

    gunicorn --worker-class gevent --workers 1 app:app

Full example: https://github.com/playerla/flask-wel-todoapp
(live: https://flask-wel-todoapp.onrender.com)

How it works
============

:meth:`webcomponent_base.IndexModel.configure_blueprint` derives the
element name, base URL and template from the model class. For base
``/todo`` it generates:

- ``GET /todo.js`` : the generated Lit component module
  (``url_for('todo-item.webcomponent')``)
- ``GET /todo/<index>`` : one item as JSON
- ``POST /todo`` : create, or update when ``index`` is set (JSON)
- ``DELETE /todo/<index>``
- ``GET /todo/all`` : all indexes
- ``GET /todo/dump`` : all items in one response; the list component
  seeds from it on load and reconnect, instead of one GET per item

Missing items answer JSON 404, a non-JSON POST answers JSON 400.

Server logic is yours: override ``get``, ``post`` or ``delete`` on
the model for auth, validation, ... or serve the API yourself with
``Todo.configure_blueprint(external_url='/api/todo')`` (see
``apiBluePrint`` in ``app.py``).

Live updates over SSE
=====================

Writes stay REST. After a POST/DELETE commits, the server publishes
``<element>.update`` or ``<element>.delete`` on the shared
``/webcomponent-events`` stream (one ``EventSource`` per page); the
event data is the item index, and the component refetches itself.
On reconnect, the list reloads from ``/dump`` in one request, so
changes missed while disconnected are reconciled.

App code can listen too, e.g. to refresh a table. ``e.data`` is the
item index:

.. code-block:: javascript

    const events = new EventSource("/webcomponent-events");
    events.addEventListener("todo.update", e => {
      const index = e.data;
      // refetch /todo/<index> and update your view
    });

Item data is cached in ``sessionStorage`` between updates.
