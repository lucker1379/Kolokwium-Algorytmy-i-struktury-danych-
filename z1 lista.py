class LinkedList:
    def __init__(this):
        this.first = None

    def AddFirst(this, data):
        this.first = {
            'data': data,
            'next': this.first
        }

    def RemoveFirst(this):
        oldNode = this.first
        if oldNode is None:
            return None
        this.first = oldNode['next']
        return oldNode['data']

    def AddLast(this, data):
        # TODO
        newNode = {
            'data': data,
            'next': None
        }

        if this.first is None:
            this.first = newNode
            return

        node = this.first
        while node['next'] is not None:
            node = node['next']

        node['next'] = newNode
