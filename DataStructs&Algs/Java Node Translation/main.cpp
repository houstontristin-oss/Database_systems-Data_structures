#include "node.h"
#include <iostream>
using namespace std;

int main() {
    Node<double> n1(3.1);
    Node<double> n2(19, &n1);
    cout << n1.getItem() << endl;
    return 0;
}
