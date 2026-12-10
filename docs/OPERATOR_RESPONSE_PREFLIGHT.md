# 실질 응답 버튼 사전 검증 계약

## 목적

실질적인 AI Electronics Lab 응답 끝에 다음 두 컨트롤이 실제 대화형 요소로 작성되었는지 확인한다.

- **Run next task** — `GenUI.issueNewTurn(canonicalPrompt)` 호출
- **Copy for new chat** — `GenUI.copy(canonicalPrompt)` 호출

두 컨트롤은 반드시 동일한 canonical prompt 변수를 사용한다. 단순 라벨, Markdown 링크, 설명 문장, 복사 가능한 코드 블록은 버튼을 대체하지 않는다.

## 응답 작성 규칙

1. 응답 최상위에서 `{@body const nextPrompt = ...}`로 하나의 canonical prompt를 정의한다.
2. 두 개의 독립된 `<button>`을 렌더링한다.
3. Run 버튼의 onClick은 `GenUI.issueNewTurn(nextPrompt)`를 직접 호출한다.
4. Copy 버튼의 onClick은 `GenUI.copy(nextPrompt)`를 직접 호출한다.
5. 두 버튼의 표시 라벨은 정확히 `Run next task`, `Copy for new chat`으로 한다.
6. 버튼은 응답의 마지막 작업 동작으로 제시한다. 개선 제안이 필요한 경우 개선 이유·효과·영향 범위와 개선하기 동작을 그 아래에 추가하되, 두 이어가기 버튼은 그대로 유지한다.

## 기계 검증

검증기: `scripts/validate_operator_response.py`

캡처한 응답 DIL 원문을 파일로 저장한 뒤 실행한다.

```sh
python scripts/validate_operator_response.py path/to/response.dil
```

표준 입력도 지원한다.

```sh
cat path/to/response.dil | python scripts/validate_operator_response.py -
```

검증기는 다음을 거부한다.

- 두 버튼 중 하나가 없거나 중복됨
- 버튼 라벨만 있고 해당 Host action이 없음
- Run과 Copy가 서로 다른 prompt 변수를 사용함
- prompt 변수가 여러 `{@body}` 블록이 존재하거나, prompt 변수가 버튼 action과 무관한 다른 블록에만 선언됨
- prompt 변수가 어떤 `{@body}` 블록에도 선언되지 않음

검증기 자체는 정상 fixture 하나와 누락·잘못된 동작·prompt 불일치·미선언·중복·다른 `{@body}` 블록 선언의 여섯 부정 fixture를 실행한다.

```sh
python scripts/validate_operator_response.py --self-test
```

이 self-test는 scaffold CI에서 실행되며 기존 repository contract unittest에서도 검사한다.

## 검증 경계 — 중요한 한계

이 검증기는 **캡처한 DIL 응답 원문**을 검사한다. GitHub Actions는 ChatGPT 호스트 UI가 생성·렌더링한 현재 대화 메시지에 접근할 수 없으므로, CI가 모든 실시간 응답의 실제 렌더링이나 모바일 화면의 클릭 성공을 보증할 수는 없다.

따라서 검증 수준을 분리한다.

- **CI PASS:** 검증기와 정상/부정 fixture가 예상대로 동작함.
- **Response-source PASS:** 해당 응답 원문을 검증기에 넣어 두 컨트롤과 동작 연결을 확인함.
- **Host interaction verified:** 실제 ChatGPT 화면에서 두 컨트롤이 표시되고 각각 올바른 동작을 하는 것을 직접 확인함. 자동화 증거가 없으면 이 상태를 주장하지 않는다.

응답 원문 캡처·검증이 불가능한 경우에는 CI PASS를 개별 응답 검증으로 둔갑시키지 않는다. 최종 응답을 작성하는 에이전트가 버튼을 직접 렌더링하고 전송 전 두 action과 동일 prompt 변수 사용을 확인해야 한다.

## 보안 및 부작용

- 검증기는 응답 원문을 실행하지 않는다.
- 네트워크, 자격 증명, 외부 서비스, 사용자 로컬 장치에 접근하지 않는다.
- 버튼 action은 실제 사용자 클릭 시에만 호출한다.
- prompt 내용의 공학적 정확성이나 안전성을 검증하지 않는다. 이는 기존 프로젝트 검토·CI·안전 게이트의 책임이다.
