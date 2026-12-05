#include "Lecturer.h"
#include <fstream>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    cout << "Hello, World!" << endl;
    
    vector<Lecturer> lecturers;

    ifstream fileIn;
    fileIn.open("../CS_Lecturers.csv");
    if (fileIn) {
        cout << "File opened" << endl;
        string header;
        // getline defaults to stopping at a newline: \n
        getline(fileIn, header);
        cout << header << endl;
        
        // declare variables
        string name = "Jane Doe", office = "Innovation E220", newline ="";
        int class1 = -1, class2 = -2, class3 = -3, class4 = -4;
        char comma;
        // read a line from the file
        // read name
        getline(fileIn, name, ',');
        cout << name << endl;
        // read office
        getline(fileIn, office, ',');
        cout << office << endl;
        // read class 1
        fileIn >> class1;
        cout << class1 << endl;
        fileIn >> comma;
        // read class 2
        fileIn >> class2;
        cout << class2 << endl;
        fileIn >> comma;
        // read class 3 try to read in and check
        fileIn >> class3;
        if (!fileIn) {
            // If true then there was no class3
            class3 = 101;
            // Need to reset the file input stream
            // So that we can keep reading in
            fileIn.clear();
        }
        cout << class3 << endl
        // read class 4
        if (fileIn.peek() == '\n' || fileIn.peek() == '\r' || fileIn.peek() == EOF)
            //There is no class4
            class4= 101;
    } else {
        fileIn >> class4;
    }
    // Get rid of the newline character at the ned of the line
    getline(&:fileIn, &:newline);
    
    
    } else {
        cout << "Error opening file" << endl;
    }
    fileIn.close();

    return 0;
}
