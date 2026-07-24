#include <iostream>
using namespace std;

void printHeader();
void displayProfile(string pet, string name, string nickname,
                    string birthday, string address,
                    string favSong, string motivation,
                    string support);
void printFooter();

int main() {

    // My Information
    string pet = "Dog";
    string name = "Ahjeorya Abella";
    string nickname = "Jo";
    string birthday = "11/03/2005";
    string address = "Pakiad, Oton";
    string favSong = "Risk it all - Bruno Mars";
    string motivation = "I practice discipline, respect, and responsibility every day.";
    string support = "These values help me grow into a responsible, confident, and successful individual.";

    printHeader();

    displayProfile(
        pet,
        name,
        nickname,
        birthday,
        address,
        favSong,
        motivation,
        support
    );

    printFooter();

    return 0;
}

void printHeader() {

    cout << "=============================================================\n";
    cout << "                 🌿 GET TO KNOW ME 🌿\n";
    cout << "=============================================================\n";
    cout << "                A little glimpse about myself\n\n";
}

void displayProfile(string pet, string name, string nickname,
                    string birthday, string address,
                    string favSong, string motivation,
                    string support) {

    if (pet == "Dog" || pet == "dog")
        cout << "🐶 🐶 🐶 DOG PERSON 🐶 🐶 🐶\n";
    else
        cout << "🐱 🐱 🐱 CAT PERSON 🐱 🐱 🐱\n";

    cout << "\n📌 PROFILE INFORMATION\n";
    cout << "-------------------------------------------------------------\n";

    cout << "👤 Name        : " << name << " (" << nickname << ")" << endl;
    cout << "🎂 Birthday    : " << birthday << endl;
    cout << "🏡 Home Base   : " << address << endl;
    cout << "🎵 On Repeat   : " << favSong << endl;
    cout << "💪 Motivation  : " << motivation << endl;
    cout << "🤝 Support     : " << support << endl;
}

void printFooter() {

    cout << "\n=============================================================\n";
    cout << "           ✨ THANK YOU FOR GETTING TO KNOW ME! ✨\n";
    cout << "=============================================================\n";
}