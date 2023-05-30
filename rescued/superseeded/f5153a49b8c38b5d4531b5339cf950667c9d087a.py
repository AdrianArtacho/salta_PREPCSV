# Pre-Process CSV

The MATLAB implementation requires a 'dataframe' with values between -100 and 100 (scaled), with columns representing the frames (transposed). It might also be beneficial to round values to closer intege to save memory (the latter point might need deep reworkings of the Matlab code to effectively save disk space).

---

## Installation

Create [virtual environment](../../../../+workflow/+Coding.md) and install requirements:

```shell
pip install -r requirements.txt
```

---

## Usage

Go to terminal and activate [virtual environment](../../../../+workflow/+Coding.md)

```shell
source .venv/bin/activate
```

Run main script `prepcsv.py`

```python
python prepcsv.py
# preprocess.py used to work as well (backup)
```

Choose source `.csv` file from the `/input` folder.

Select the input type:

![input-type](images/input-type.png)

Select how to sort the features:

![sort-features](images/sort-features.png)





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

---

## To-Do

* fix the deprecation warning concerning append (use concat instead). Solution documented in *+coding.md*.
* the Choose source dialogue (I believe is part  of the `gui_abstractions`) should go straigt to the choosing interface, without first asking me to confirm the folder...
