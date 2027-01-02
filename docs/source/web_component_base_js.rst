.. _web_component_base_js:

Webcomponent_base JS module
===========================

Generated per component from ``webcomponent_base.js``; no socket
library to load. Live updates arrive over the shared
``/webcomponent-events`` Server-Sent Events stream: one
``EventSource`` per page, event names ``<element>.update`` /
``<element>.delete``, ``e.data`` is the item index (see
:ref:`introduction`).

.. class:: Item

    .. method:: Item.newItem(properties)
        :async:

        Create the item on the backend (POST). Use directly after
        ``document.createElement``; the constructor takes no
        parameters.

    .. method:: Item.set()

        Update the item on the backend (POST of its properties).

    .. method:: Item.delete_()

        Delete the item on the backend (DELETE) and the frontend.

Example: ``<example-item index=2></example-item>``

.. class:: ItemForm

    .. method:: ItemForm.add_event()

        Create an orphan :class:`Item` from the form inputs (input id
        = property name) and POST it. Fires ``item-created`` with
        the new item as ``e.detail``.

    .. method:: ItemForm.change_event()

        POST the form inputs as an update of the current item.

Example: ``<form-example-item></form-example-item>``

.. class:: ItemList

    .. attribute:: items[]

        The dynamic list of components. Seeds from ``/dump`` in one
        request on load and reconnect (falling back to ``/all`` for
        external APIs without ``/dump``).

Example: ``<ul-example-item></ul-example-item>``
