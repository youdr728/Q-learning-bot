import algorithm as QLearning
import commandcenter as pycc

class test:
    if __name__ == '__main__':
        QL = QLearning.QLearning(pycc.IDABot)
        QL.save_data(QL.TABLEFILE, 'testStateAction_1', 3.14)
        QL.save_data(QL.TABLEFILE, 'testStateAction_2', 9.61)


        QL.save_data(QL.TABLEFILE, 'testStateAction_3', 7.23)
        QL.save_data(QL.TABLEFILE, 'testStateAction_3', 10.23)
        QL.save_data(QL.TABLEFILE, 'testStateAction_2', 1.61)
