# Latin Dictionary for the Terminal

## Description

This is a program that serves as a Latin dictionary accessible through the terminal. Currently, it contains information derived from the Lewis and Short dictionary as provided by Perseus [here] (https://github.com/PerseusDL/lexica/tree/master/CTS_XML_TEI/perseus/pdllex/lat/ls)

## Installation

Currently available only for Linux. This has been tested on Ubuntu and Lubuntu only, so I'm not sure if it will work on other distros but you are welcome to try.

Before installing, make sure that ~/.local/bin is in your PATH environment variable. You can check this by running

```
echo $PATH
```

and checking if it's in the output. If not, add it with

```
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

To install enter the following into your terminal:

```
curl -fsSL https://raw.githubusercontent.com/territus768-bit/latdict-for-cmd/main/install.sh | bash
```

Windows and MacOS installations will be available soon, hopefully. You are welcome to download this repo and set it up youself, if you like
## Usage

After installing correctly, you should be able to enter

```
lookup <word>
```

in your terminal in any directory. If <word> exists in the dictionary, then all entries matching <word> will be printed. If not, then a menu with suggestions will be printed. This is primarily intended for provided approximte matches when a spelling error is made.

Please note that the Lewis and Short dictionary, which is currently the only supported dictionary, uses "j" in place of consonant "i." So, if you want to search for "iuvo," type in "iuvo."
