Draws this tiling pattern using turtle:

![Floor tiled with changing colors in square shapes](tiles.png)

Found in the Museum Dar Bat'ha in Fes, Morocco.

Created for fun without the help of AI.
It took me around 2 hours to get the first big square on the top left, and 3 more hours for the tiling of multiple big squares.
My first approach was to create one entire big square, including the black borders. Then I refactored to handle the borders separately, which made tiling multiple big squares easier.

To make it run on a Mac, you might need to install python-tk: `brew install python-tk@3.14`
