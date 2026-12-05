//
// Created by Lisa Dion on 1/22/24.
//

#ifndef LECTURER_LECTURER_H
#define LECTURER_LECTURER_H

#include <string>
using std::string;

class Lecturer {
private:
    int class1, class2, class3, class4;
    string name, office;

public:
    // Constructors
    Lecturer() {
        class1 = class2 = class3 = class4 = 1000;
        name = "Jane Doe";
        office = "Innovation E220";
    }

    Lecturer(string name, string office, int class1, int class2, int class3, int class4) {
        this->name = name;
        this->office = office;
        this->class1 = class1;
        this->class2 = class2;
        this->class3 = class3;
        this->class4 = class4;
    }

    // Getters
    string getName() const {
        return name;
    }

    string getOffice() const {
        return office;
    }

    int getClass1() const {
        return class1;
    }

    int getClass2() const {
        return class2;
    }

    int getClass3() const {
        return class3;
    }

    int getClass4() const {
        return class4;
    }

    // Setters
    void setName(string name) {
        this->name = name;
    }

    void setOffice(string office) {
        this->office = office;
    }

    void setClass1(int class1) {
        this->class1 = class1;
    }

    void setClass2(int class2) {
        this->class2 = class2;
    }

    void setClass3(int class3) {
        this->class3 = class3;
    }

    void setClass4(int class4) {
        this->class4 = class4;
    }
};

#endif //LECTURER_LECTURER_H
