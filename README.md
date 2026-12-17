# peanut-butter-code

Hide a message in the capitalization of dog noises.

```
> python encode.py "GIVE ME HAM"
waRF WaRf wARf WArf gRrRRRrRRr WArF waRf WARf WArF warf warF wARf Grr

> python decode.py "waRF WaRf wARf WArf gRrRRRrRRr WArF waRf WARf WArF warf warF wARf Grr"
GIVE ME HAM
```

## How it works

1. Each letter becomes a 5-bit number: `A` = 1 = `00001` ... `Z` = 26 = `11010`.
   A space is 27 = `11011`. Anything else (digits, punctuation) is dropped.
2. The bits are written into the case of each letter of a stream of words:
   **UPPERCASE = 1, lowercase = 0**.
3. The words are picked at random: `warf` (4 bits) about 80% of the time, and
   `grr` with 2-10 `r`s (3-11 bits) the other 20%. When fewer than 4 bits are
   left, a `grr` finishes the run, padded with lowercase (0s).
4. A group of `00000` is padding and means nothing, so any run of extra 0s is ignored.
5. **Pancake exception:** the word `PANCAKE` in the message appears as a plain
   `Pancake` in the ciphertext. The bits before it are padded with 0s, and the
   message resumes after it.

```
> python encode.py "I like pancake"
gRrrRRRrRRr GRrr wArf WaRf GRrrRrRR WaRF Pancake
```

Every run of the encoder gives a different ciphertext; they all decode to the same message.
The decoded message is always in uppercase.

## Running on Windows

You need Python 3.10 or newer (check with `python --version`). No other packages are needed.

Get the code:

```powershell
git clone https://github.com/csibbach/peanut-butter-code.git
cd peanut-butter-code
```

Encode (put the message in quotes):

```powershell
python encode.py "GIVE ME HAM"
```

Decode (put the ciphertext in quotes):

```powershell
python decode.py "waRF WaRf wARf WArf gRrRRRrRRr WArF waRf WARf WArF warf warF wARf Grr"
```

Round trip in one go (PowerShell):

```powershell
python decode.py (python encode.py "I LIKE PANCAKE")
```

If `python` isn't found, try `py` instead (`py encode.py "GIVE ME HAM"`).
