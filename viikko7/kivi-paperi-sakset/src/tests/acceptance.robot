*** Settings ***
Library           Browser
Library           Process
Suite Setup       Start Application
Suite Teardown    Stop Application
Test Setup        Open Game Page
Test Teardown     Close Context

*** Variables ***
${BASE_URL}       http://127.0.0.1:5001
${PROJECT_ROOT}   ${CURDIR}/../..

*** Test Cases ***
Player One Wins At Three To One And Further Moves Are Rejected
    Start Game    a
    FOR    ${round}    IN RANGE    2
        Play Player Versus Player Round    s    p
    END
    Play Player Versus Player Round    p    s
    Play Player Versus Player Round    s    p

    ${score}=    Get Text    id=score
    Should Be Equal    ${score}    Pelitilanne: 3 - 1
    ${result}=    Get Text    id=game-over
    Should Be Equal    ${result}    Pelaaja 1 voitti pelin.
    Get Element Count    id=play-move    ==    0

    ${game_url}=    Get Url
    ${status}=    Evaluate
    ...    urllib.request.urlopen(urllib.request.Request("${game_url}/siirto", data=b"ekan_siirto=k&tokan_siirto=s", method="POST")).status
    ...    modules=urllib.request
    Should Be Equal As Integers    ${status}    200
    Go To    ${game_url}
    ${score}=    Get Text    id=score
    Should Be Equal    ${score}    Pelitilanne: 3 - 1

Player One Needs Three Wins And A Two Win Lead
    Start Game    a
    ${mode}=    Get Text    id=game-mode
    Should Be Equal    ${mode}    Pelaaja vastaan pelaaja

    FOR    ${round}    IN RANGE    2
        Play Player Versus Player Round    s    p
    END

    Play Player Versus Player Round    k    k
    ${ties}=    Get Text    id=ties
    Should Be Equal    ${ties}    Tasapelit: 1

    FOR    ${round}    IN RANGE    2
        Play Player Versus Player Round    p    s
    END
    ${score}=    Get Text    id=score
    Should Be Equal    ${score}    Pelitilanne: 2 - 2

    Play Player Versus Player Round    s    p
    ${score}=    Get Text    id=score
    Should Be Equal    ${score}    Pelitilanne: 3 - 2
    ${status}=    Get Text    id=game-state
    Should Be Equal    ${status}    Peli jatkuu

    Play Player Versus Player Round    s    p
    ${score}=    Get Text    id=score
    Should Be Equal    ${score}    Pelitilanne: 4 - 2
    ${result}=    Get Text    id=game-over
    Should Be Equal    ${result}    Pelaaja 1 voitti pelin.
    Get Element Count    id=play-move    ==    0

Game Continues At Three All
    Start Game    a
    FOR    ${round}    IN RANGE    3
        Play Player Versus Player Round    s    p
        Play Player Versus Player Round    p    s
    END

    ${score}=    Get Text    id=score
    Should Be Equal    ${score}    Pelitilanne: 3 - 3
    ${status}=    Get Text    id=game-state
    Should Be Equal    ${status}    Peli jatkuu
    Get Element Count    id=game-over    ==    0

Player Two Needs Three Wins And A Two Win Lead
    Start Game    a

    FOR    ${round}    IN RANGE    2
        Play Player Versus Player Round    p    s
    END
    Play Player Versus Player Round    k    k
    FOR    ${round}    IN RANGE    2
        Play Player Versus Player Round    s    p
    END

    Play Player Versus Player Round    p    s
    ${score}=    Get Text    id=score
    Should Be Equal    ${score}    Pelitilanne: 2 - 3
    ${status}=    Get Text    id=game-state
    Should Be Equal    ${status}    Peli jatkuu

    Play Player Versus Player Round    p    s
    ${score}=    Get Text    id=score
    Should Be Equal    ${score}    Pelitilanne: 2 - 4
    ${result}=    Get Text    id=game-over
    Should Be Equal    ${result}    Pelaaja 2 voitti pelin.

Simple AI Game Can Be Played
    Start Game    b
    ${mode}=    Get Text    id=game-mode
    Should Be Equal    ${mode}    Pelaaja vastaan tekoäly

    @{moves}=    Create List    s    k    p
    FOR    ${move}    IN    @{moves}
        Click    id=first-${move}
        Click    id=play-move
    END

    ${score}=    Get Text    id=score
    Should Be Equal    ${score}    Pelitilanne: 3 - 0
    ${result}=    Get Text    id=game-over
    Should Be Equal    ${result}    Pelaaja 1 voitti pelin.

Advanced AI Game Records A Round
    Start Game    c
    ${mode}=    Get Text    id=game-mode
    Should Be Equal    ${mode}    Pelaaja vastaan parannettu tekoäly

    Click    id=first-k
    Click    id=play-move
    ${round}=    Get Text    id=last-round
    Should Contain    ${round}    tietokone: kivi
    ${ties}=    Get Text    id=ties
    Should Be Equal    ${ties}    Tasapelit: 1
    ${score}=    Get Text    id=score
    Should Be Equal    ${score}    Pelitilanne: 0 - 0
    ${status}=    Get Text    id=game-state
    Should Be Equal    ${status}    Peli jatkuu

*** Keywords ***
Start Application
    ${process}=    Start Process    uv    run    python    src/webapp.py
    ...    cwd=${PROJECT_ROOT}    stdout=/dev/null    stderr=/dev/null
    Set Suite Variable    ${SERVER_PROCESS}    ${process}
    Wait Until Keyword Succeeds    30s    1s    Server Should Be Ready
    New Browser    browser=chromium    headless=True

Stop Application
    Close Browser
    Terminate Process    ${SERVER_PROCESS}    kill=True

Open Game Page
    New Context
    New Page    ${BASE_URL}

Server Should Be Ready
    ${status}=    Evaluate
    ...    urllib.request.urlopen("http://127.0.0.1:5001").status
    ...    modules=urllib.request
    Should Be Equal As Integers    ${status}    200

Start Game
    [Arguments]    ${mode}
    Click    id=mode-${mode}

Play Player Versus Player Round
    [Arguments]    ${first_move}    ${second_move}
    Click    id=first-${first_move}
    Click    id=second-${second_move}
    Click    id=play-move
