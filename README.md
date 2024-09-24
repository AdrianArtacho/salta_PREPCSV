# Pre-Process CSV

The MATLAB implementation requires a 'dataframe' with values between -100 and 100 (scaled), with columns representing the frames (transposed). It might also be beneficial to round values to the closer integer to save memory (the latter might need deep reworkings of the Matlab code to effectively save disk space).

This module takes in different inut formats (see below) as `.csv` files, and yields a preprocessed .csv fil that TMM can make sense of.

---

## Installation

Create [virtual environment](../../../../+workflow/+Coding.md) and install requirements:

```bash
python3 -m venv ./.venv
source .venv/bin/activate

pip install -r requirements.txt
```

---

## Usage

Go to terminal and activate [virtual environment](../../../../+workflow/+Coding.md)

```shell
source .venv/bin/activate
```

If the column names are malformed, run this little script to name them as needed:

```python
python FILTERED.py
```

Then, you are ready to run the main script `PREPCSV.py`

```python
python PREPCSV.py
# preprocess.py used to work as well (backup)
```

Choose source `.csv` file from the `/INPUT` folder.

![choose-source](doc/images/prepc_choose-source.png)

Select the input type:

![input-type](doc/images/prepc_input-type.png)

Select how to sort the features:

![sort-features](doc/images/prepc_sort-features.png)

Pick number of features to be extracted...

![pick-features](doc/images/prepc_pick-features.png)

Choose whether to trim the seconds at the beginning or the end of the sequence:

![trim](doc/images/prepc_trim.png)

Choose whether to transpose Rows and Columns (necessary for the TMM method):

![transpose](doc/images/prepc_transpose.png)

Choose whether to scale the values in the dataframe...

![scale](doc/images/prepc_scale.png)

Choose whether or not to round values to the closest integer (to save space):

![round-values](doc/images/prepc_round-values.png)

The file will be savedin the `/OUTPUT` folder with a name derived from the original file (e.g. `Damiansolo_piped.csv` name as follows:

> `Original_file_name`+`E`+`33`+`_tsr`

The letter `E` refers to the soring criterium (Entropy)

> `E` = Entropy

The number `33` states the number of features included in the preprocessing.

The letters after that are tags for the different processes:

> `t` = transposed rows x Columns
> 
> `s` = scale between -100 < i > +100
> 
> `r` = rounded to the closest integer

---

### Preprocessing in batch

Run the wrapper file:

```python
python prepcsv_batch.py
```

Make sure to set the arguments explained in that file...

---

### Feature Fusion

The idea is to select which features to process, as well as combining the features from different modalities (including an estimated weighting).

---

## Log~

### Issue with dtypes

Basically this issue:

```shell
Columns have mixed types. Specify dtype option on import or set low_memory=False
```

I found the solution [here](https://www.roelpeters.be/solved-dtypewarning-columns-have-mixed-types-specify-dtype-option-on-import-or-set-low-memory-in-pandas/).

---

#### New issue

Nely (2023) encountered issue:

```python
raise KeyError(key) from err
KeyError: 'x0'
```

Is this specific to a sort criterium?

> nope

What does the error `raise KeyError(key) from err`  mean?

>  trying to access a key that isn’t in a [dictionary](https://realpython.com/python-dicts/) (`dict`).

Follow the exception lines...

> gui_sort.py | 134

Let's compare working mediapipe files, with the one that we're struggling with:

#### New issue

```python
print(returned["num_rows"])
TypeError: 'NoneType' object is not subscriptable
```

basically, `pyt.df.csv_tester.py` is not returning a "num_rows" list.


---

## To-Do

- For the PyAudioAnalysis features, the text file accompanyibg the csv output, has a different name (!) like one less number!

- 
