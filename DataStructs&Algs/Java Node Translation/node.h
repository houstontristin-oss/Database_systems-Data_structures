//
// Created by Tristin Houston on 1/26/24.
//  template<typename T>

#ifndef LINKED_LIST_B_NODE_H
#define LINKED_LIST_B_NODE_H

template<typename Object>
class Node {
private:
    Object item;
    // The asterisk makes this a pointer to a Node
    // which will store a reference/memory address
    Node* next;

public:

    Node(Object newItem) {
        item = newItem;
        next = nullptr;
    }

    Node(Object newItem, Node* nextNode) {
        item = newItem;
        next = nextNode;
    }

    void setItem(Object newItem) {
        item = newItem;
    }

    Object getItem() {
        return item;
    }

    /** set next field  of Node
        @param nextNode, to set next field to
    */
    void setNext(Node* nextNode) {
        next = nextNode;
    }

    /** get next field  Node
        @return next field
    */
    Node* getNext() {
        return next;
    }
};

#endif //LINKED_LIST_B_NODE_H
