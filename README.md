# TODO
* Laat een gratis blikje vallen
* Laat een blikje met prijs vallen
* Cassière rekent af met voldoende krediet
* Cassière rekent af met onvoldoende krediet
* Cassière rekent af met te veel krediet
* iets met de knop....



# NOTES

```C#
public interface ButtonsLib
    int GetButtonState(int buttonNo); // -1 = down; 0 = up
public interface CoinMachineLib
    void OnCoinInserted(Action<int> callable);
    void OnChangeRequested(Action callable);
    void ReturnChange();
public interface DispenserLib
    void Release(int number);
    void Reset(int number); // reset 500ms after OnDropped event to prevent blocking
    void OnDropped(Action callable);
public interface DisplayLib
    void Show(int line, string message); 
    // 2 lines of 16 characters; crashes if length > 16
public interface BinLib
    int GetState(); // -1 = full, 0 = empty
```