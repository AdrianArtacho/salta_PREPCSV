# Pre-Process CSVVVVV

The MATLAB implementation requires a 'dataframe' with values between -100 and 100 (scaled), with columns representing the frames (transposed). It might also be beneficial to round values to closer intege to save memory (the latter point might need deep reworkings of the Matlab code to effectively save disk space).

---

## Usage

* activate [virtual environment](../../../+workflow/+Coding.md)

```shell
source .venv/bin/activate
```

* run main script `prepcsv.py`

```python
    python prepcsv.py
    #preprocess used to work as well (backup)
```

---

### Preprocessing in batch

Run the wrapper file:

```python
python prepcsv_batch.py
```

Make sure to set the arguments explained in that file...

---

## Log~

### Issue with dtypes

Basically this issue:

```shell
Columns have mixed types. Specify dtype option on import or set low_memory=False
```

I found the solution [here](https://www.roelpeters.be/solved-dtypewarning-columns-have-mixed-types-specify-dtype-option-on-import-or-set-low-memory-in-pandas/).

## To-Do

* fix the deprecation warning concerning append (use concat instead). Solution documented in *+coding.md*.
