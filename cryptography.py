:root {
    --border-style: .25em solid rgb(32, 26, 191);
}

body {
    font-size: 20px;
    padding: 15px;
    background-color: aquamarine;
    font-family: 'Trebuchet MS', 'Lucida Sans Unicode', 'Lucida Grande', 'Lucida Sans', Arial, sans-serif;
    color: midnightblue;
}

h1 {
    position: fixed;
    z-index: 20;
    font-size: 50px;
}

table {
    border-collapse: separate;
    font-size: 30px;
}

h3, li {
    padding: 0.3em;
    margin: 1em;
}

td, th {
    border: 1px solid skyblue;
    padding: 8px;
}

.centre {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 1em;
    margin: 2em;
}

.quickstats {
    border: var(--border-style);
    border-radius: 0.25em;
    display: inline-block;
    float: left;
}