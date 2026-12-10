<a name="readme-top"></a>
<!-- PROJECT LOGO -->
<br />
<div align="center">
  <a href="https://github.com/Wajktor13/security-camera">
    <img src="./security-camera/assets/eye_icon.png" alt="Logo" width="80" height="80">
  </a>

<h3 align="center">Security Camera</h3>

  <p align="center">
    GUI app that turns any camera into useful surveillance camera
    <br/>
    <a href="https://github.com/Wajktor13/security-camera/issues">Report Bug or Request Feature</a>
  </p>
</div>



<!-- TABLE OF CONTENTS -->
<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-project">About The Project</a>
      <ul>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#prerequisites">Prerequisites</a></li>
        <li><a href="#installation">Installation</a></li>
        <li><a href="#API">api</a></li>
      </ul>
    </li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>



<!-- ABOUT THE PROJECT -->
## About The Project

![image (3)](https://github.com/Wajktor13/security-camera/assets/76243064/362724ac-29b6-4114-ade6-fe8a6125939d)

Security Camera is an easy to use GUI app that provides functionalities similar to typical software of a surveillance camera (or even more!).
Some of the currently available features:
* neat GUI
* continuous and emergency recording
* motion detection
* buffer for emergency recordings
* system and email notifications
* uploading recordings to google drive
* various recording and preview modes
* saving settings to JSON
* debug log
* adjustable parameters (check <a href="#usage">usage</a>)

The project came to life as a final assignment for a Python Course at the AGH University. It was created in collaboration with [@Xavvee](https://github.com/Xavvee).


<p align="right">(<a href="#readme-top">back to top</a>)</p>



### Built With

[![Python](https://img.shields.io/static/v1?style=for-the-badge&message=Python&color=3776AB&logo=Python&logoColor=FFFFFF&label=)](https://www.python.org/)
[![OpenCV](https://img.shields.io/static/v1?style=for-the-badge&message=OpenCV&color=5C3EE8&logo=OpenCV&logoColor=FFFFFF&label=)](https://opencv.org/)
[![Google Drive](https://img.shields.io/static/v1?style=for-the-badge&message=Google+Drive+API&color=4285F4&logo=Google+Drive&logoColor=FFFFFF&label=)](https://drive.google.com)
[![Gmail](https://img.shields.io/static/v1?style=for-the-badge&message=Gmail+API&color=EA4335&logo=Gmail&logoColor=FFFFFF&label=)](https://mail.google.com)


<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- GETTING STARTED -->
## Getting Started
### Prerequisites

* Python 3.10–3.14 with **Tkinter** and a graphical desktop session.
* [uv](https://docs.astral.sh/uv/getting-started/installation/) for managing the virtual environment and dependencies.
* A webcam for live surveillance and Git if you plan to clone the repository.

On Ubuntu or Debian, install Tkinter for the system Python.

```sh
sudo apt update
sudo apt install python3-tk
```

Linux desktop notifications use `notify-send`. If it is missing, install `libnotify-bin` on Ubuntu or Debian with `sudo apt install libnotify-bin`.

On Windows and macOS, the [official Python 3.14 installers](https://www.python.org/downloads/) include Tcl/Tk.

### Installation

Clone the repository and open its root directory, or open the extracted release folder that contains `pyproject.toml`.

```sh
git clone https://github.com/Wajktor13/security-camera.git
cd security-camera
```

From the project root, run the app on Linux, macOS, or Windows.

```sh
uv run --locked python security-camera/src/run.py
```

Use the same command for later launches. uv creates `.venv` as needed and installs the dependencies from `uv.lock`. The app creates its recording and log folders under `security-camera/` as needed, and uses built-in defaults if its settings file is missing or unreadable.

To verify Tkinter, run `uv run --locked python -m tkinter`. A small demo window should open. On Ubuntu or Debian, if uv is using a different interpreter from the one provided by your distribution, use `uv run --locked --python /usr/bin/python3 python -m tkinter` and pass the same `--python` option when launching the app. See the [Tkinter documentation](https://docs.python.org/3/library/tkinter.html).

Run the existing test suite with `uv run --locked pytest security-camera/tests`. The camera tests require a webcam at index 0.

### API

If you want to use email notifications and uploading to Google Drive, you need your own API keys.
<br/>
<br/>
_tutorial coming soon_


<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- USAGE EXAMPLES -->
## Usage

![image (4)](https://github.com/Wajktor13/security-camera/assets/76243064/66693563-27b8-47be-8d27-76a6d6b6a6f6)
![image (1)](https://github.com/Wajktor13/security-camera/assets/76243064/0a56457b-22df-4196-961a-e30407f7b273)
![image (2)](https://github.com/Wajktor13/security-camera/assets/76243064/b96aef6d-64b2-4f77-96a8-1fe9ad655319)

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- ROADMAP -->
## Roadmap

TODO:
- [ ] stats
- [ ] low resources consumption mode
- [ ] recording schedule

See the [open issues](https://github.com/github_username/repo_name/issues) for a full list of proposed features (and known issues).

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- CONTRIBUTING -->
## Contributing

Contributions are what make the open source community such an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

If you have a suggestion that would make this better, please fork the repo and create a pull request. You can also simply open an issue with the tag "enhancement".
Don't forget to give the project a star! Thanks again!

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- LICENSE -->
## License

Distributed under the Apache License 2.0. See [LICENSE](https://github.com/Wajktor13/security-camera/blob/main/LICENSE) for more information.

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- CONTACT -->
## Contact

Wiktor Wilkusz - wiktorwilkusz13@gmail.com

Project link: https://github.com/Wajktor13/security-camera

<p align="right">(<a href="#readme-top">back to top</a>)</p>



<!-- ACKNOWLEDGMENTS -->
## Acknowledgments
* [Python](https://www.python.org/)
* [OpenCV](https://opencv.org/)
* [custom tkinter theme](https://github.com/rdbende/Forest-ttk-theme)

<p align="right">(<a href="#readme-top">back to top</a>)</p>
