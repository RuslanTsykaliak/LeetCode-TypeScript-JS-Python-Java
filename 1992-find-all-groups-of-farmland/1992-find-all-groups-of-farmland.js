/**
 * @param {number[][]} land
 * @return {number[][]}
 */
var findFarmland = function (land) {
    const output = [];

    let topX = 0;
    let topY = 0;
    let lastX = 0;
    let lastY = 0;

    const traverse = (row, col) => {
        if (land[row][col] === 0) {
            return;
        }

        topX = topX < row ? topX : row;
        topY = topY < col ? topY : col;
        lastX = lastX > row ? lastX : row;
        lastY = lastY > col ? lastY : col;

        land[row][col] = 0;

        if (row > 0) traverse(row - 1, col);
        if (row < land.length - 1) traverse(row + 1, col);
        if (col > 0) traverse(row, col - 1);
        if (col < land[0].length - 1) traverse(row, col + 1);
    };

    for (let row = 0; row < land.length; row += 1) {
        for (let col = 0; col < land[0].length; col += 1) {
            if (land[row][col] === 1) {
                topX = row;
                topY = col;
                lastX = row;
                lastY = col;
                traverse(row, col);
                output.push([topX, topY, lastX, lastY]);
            }
        }
    }

    return output;
};