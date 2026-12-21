from pathlib import Path
import shutil, tarfile, zipfile
from urllib.request import urlretrieve

data = Path("data")
data.mkdir(exist_ok=True)
needed = {"yelp_academic_dataset_" + name: name for name in ["business.json","checkin.json"]}
with zipfile.ZipFile("Yelp-JSON.zip") as archive:
    with archive.open("Yelp JSON/yelp_dataset.tar") as stream:
        with tarfile.open(fileobj=stream, mode="r|gz") as files:
            for member in files:
                if member.name in needed:
                    with (data / needed.pop(member.name)).open("wb") as output:
                        shutil.copyfileobj(files.extractfile(member), output)
                if not needed:
                    break
if needed:
    raise ValueError("Missing Yelp files")
urlretrieve("https://www2.census.gov/programs-surveys/popest/datasets/2020-2021/cities/totals/sub-est2021_all.csv", data / "cities.csv")
